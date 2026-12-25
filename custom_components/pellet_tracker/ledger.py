"""Durable journal with serialized writes and optimistic concurrency."""

import asyncio
from copy import deepcopy
from uuid import uuid4

from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.util import dt as dt_util

from .backup import prepare_backup
from .const import DOMAIN
from .model import calculate, validate
from .reports import enrich_summary
from .runtime import runtime_hours
from .settings import merged_settings
from .shared_stock import reserve_for, reserve_id
from .stove import stove_status


class Ledger(DataUpdateCoordinator):
    """Persist before publishing state; never mutate a failed transaction."""

    def __init__(self, hass, entry):
        import logging

        super().__init__(
            hass, logging.getLogger(__name__), name=entry.title, config_entry=entry
        )
        self.hass = hass
        self.entry = entry
        self.store = Store(hass, 1, f"{DOMAIN}.{entry.entry_id}")
        self.journal = {"revision": 0, "events": [], "audit": []}
        self.lock = asyncio.Lock()
        self.notifier = None
        self.reserve = None

    @property
    def settings(self):
        return merged_settings(self.entry)

    @property
    def today(self):
        return dt_util.now().date().isoformat()

    def snapshot(self, journal=None):
        journal = self.journal if journal is None else journal
        events = (
            self.reserve.events(self.entry.entry_id, journal)
            if self.reserve
            else journal["events"]
        )
        shared = self.reserve is not None and len(self.reserve.journals) > 1
        summary = calculate(
            events,
            self.today,
            self.entry.data.get("season_month", 7),
            self.settings["estimate_window"],
            self.entry.entry_id if shared else None,
        )
        summary["shared_stock"] = shared
        summary["stock_source"] = (
            self.reserve.identity if shared else self.entry.entry_id
        )
        summary["stove_status"] = stove_status(self.hass, self.settings)
        summary["cleaning_hours_reading"] = runtime_hours(self.hass, self.settings)
        return enrich_summary(
            summary,
            [
                e
                for e in events
                if e["kind"] != "stock_migration"
                and (
                    not shared
                    or e["stove_id"] == self.entry.entry_id
                    or not e.get("stock_private")
                    and e["kind"] in {"purchase", "adjust"}
                )
            ],
            self.settings.get("season_budgets", {}),
            self.entry.data.get("season_month", 7),
        )

    async def async_load(self):
        if self.hass is not None:
            self.reserve = await reserve_for(self.hass, self.entry)
            self.lock = self.reserve.lock
            self.reserve.ledgers[self.entry.entry_id] = self
        saved = (
            self.reserve.journals[self.entry.entry_id]
            if self.reserve
            else await self.store.async_load()
        )
        if saved is not None:
            self.journal = saved
        self.async_set_updated_data(self.snapshot())
        if self.reserve:
            for peer in self.reserve.ledgers.values():
                if peer is not self:
                    peer.async_set_updated_data(peer.snapshot())

    async def async_refresh_date(self, _now):
        self.async_set_updated_data(self.snapshot())
        if self.notifier and dt_util.now().hour == self.settings["notify_hour"]:
            await self.notifier.async_check(reminders=True)

    async def transact(self, operation, payload, revision, actor):
        async with self.lock:
            if self.reserve and reserve_id(self.entry) != self.reserve.identity:
                raise ValueError("Reserve is being reloaded. Try again shortly.")
            if revision is not None and revision != self.journal["revision"]:
                raise ValueError("Journal changed. Refresh before saving.")
            candidate = deepcopy(self.journal)
            events = candidate["events"]
            if operation == "restore_backup":
                restored, preview = prepare_backup(
                    payload.get("backup"),
                    self.today,
                    self.entry.data.get("season_month", 7),
                    self.entry.data.get("currency", "EUR"),
                    events,
                )
                if payload.get("digest") != preview["digest"]:
                    raise ValueError("Backup changed. Preview again before restoring.")
                # A failed checkpoint must prevent the destructive replacement.
                await Store(
                    self.hass, 1, f"{DOMAIN}_recovery.{self.entry.entry_id}"
                ).async_save(
                    {
                        "schema_version": 1,
                        **deepcopy(self.journal),
                        "name": self.entry.title,
                        "currency": self.entry.data.get("currency", "EUR"),
                        "season_month": self.entry.data.get("season_month", 7),
                        "reason": "before_restore",
                        "saved_at": dt_util.utcnow().isoformat(),
                    }
                )
                candidate["events"] = events = restored
            elif operation == "undo":
                last = candidate["audit"][-1] if candidate["audit"] else None
                if (
                    not last
                    or last["action"] != "add"
                    or last["revision"] != candidate["revision"]
                ):
                    raise ValueError("Only the latest entry can be undone")
                identifiers = {e["id"] for e in last["after"]}
                for event in events:
                    if event["id"] in identifiers:
                        event["voided"] = True
            elif operation in {"add", "edit", "patch"}:
                if operation == "patch":
                    existing = next(
                        (
                            e
                            for e in events
                            if e["id"] == payload.get("id") and not e.get("voided")
                        ),
                        None,
                    )
                    if existing is None:
                        raise ValueError("Operation not found")
                    changed_date = (
                        payload.get("date", existing["date"]) != existing["date"]
                    )
                    payload = {**existing, **payload}
                    if changed_date:
                        payload.pop("season", None)
                normalized = validate(payload, self.today)
                if operation in {"edit", "patch"}:
                    event = next(
                        (
                            e
                            for e in events
                            if e["id"] == payload.get("id") and not e.get("voided")
                        ),
                        None,
                    )
                    if event is None:
                        raise ValueError("Operation not found")
                    identity = {"id": event["id"], "order": event["order"]}
                    if "stock_order" in event:
                        identity["stock_order"] = event["stock_order"]
                    event.clear()
                    event.update({**normalized, **identity})
                else:
                    request_id = payload.get("request_id")
                    identifier = f"request:{request_id}" if request_id else str(uuid4())
                    if request_id:
                        if not isinstance(request_id, str) or len(request_id) > 160:
                            raise ValueError("Invalid request identifier")
                        existing = next(
                            (e for e in events if e["id"] == identifier), None
                        )
                        if existing:
                            if any(existing.get(k) != v for k, v in normalized.items()):
                                raise ValueError(
                                    "Request identifier already used for another operation"
                                )
                            if any(
                                e["id"] == f"{identifier}:clean" for e in events
                            ) != (
                                payload.get("cleaned") is True
                                and normalized["kind"] != "clean"
                            ):
                                raise ValueError(
                                    "Request identifier already used for another operation"
                                )
                            return
                    events.append(
                        {**normalized, "id": identifier, "order": len(events)}
                    )
                    if payload.get("cleaned") is True and normalized["kind"] != "clean":
                        events.append(
                            {
                                **validate(
                                    {
                                        "kind": "clean",
                                        "date": normalized["date"],
                                        "comment": "Nettoyage enregistré avec l’opération",
                                    },
                                    self.today,
                                ),
                                **(
                                    {"season": normalized["season"]}
                                    if normalized.get("season")
                                    else {}
                                ),
                                "id": f"{identifier}:clean",
                                "order": len(events),
                            }
                        )
            elif operation in {"void", "restore"}:
                event = next(
                    (
                        e
                        for e in events
                        if e["id"] == payload.get("id")
                        and bool(e.get("voided")) == (operation == "restore")
                    ),
                    None,
                )
                if event is None:
                    raise ValueError("Operation not found")
                event["voided"] = operation == "void"
            elif operation == "import":
                incoming = payload.get("events")
                if not isinstance(incoming, list) or len(incoming) > 10000:
                    raise ValueError("Import expects at most 10000 operations")
                known = {e["id"] for e in events}
                for raw in incoming:
                    if not isinstance(raw, dict):
                        raise TypeError("Each imported operation must be an object")
                    identifier = str(raw.get("id", ""))
                    if not identifier or len(identifier) > 200:
                        raise ValueError("Import requires stable operation IDs")
                    if identifier in known:
                        continue
                    events.append(
                        {
                            **validate(raw, self.today),
                            "id": identifier,
                            "order": len(events),
                            **({"voided": True} if raw.get("voided") is True else {}),
                        }
                    )
                    known.add(identifier)
            else:
                raise ValueError("Unknown journal action")
            if self.reserve:
                cutoff = max(
                    (
                        migration["date"]
                        for migration in getattr(
                            self.reserve, "migrations", {}
                        ).values()
                    ),
                    default=None,
                )
                previous_events = {
                    event["id"]: event for event in self.journal["events"]
                }
                for event in events:
                    previous = previous_events.get(event["id"])
                    if (
                        cutoff
                        and event["kind"] in {"purchase", "use", "loss", "adjust"}
                        and (
                            (previous is None and event["date"] < cutoff)
                            or (
                                previous is not None
                                and event["date"] != previous["date"]
                                and min(event["date"], previous["date"]) <= cutoff
                            )
                        )
                    ):
                        raise ValueError(
                            f"Stock operation crosses reserve migration on {cutoff}"
                        )
                previous_orders = {
                    event["id"]: event.get("stock_order")
                    for event in self.journal["events"]
                }
                known_events = self.reserve.events(self.entry.entry_id, self.journal)
                next_order = (
                    max((event["order"] for event in known_events), default=-1) + 1
                )
                for event in events:
                    if "stock_order" not in event:
                        event["stock_order"] = previous_orders.get(event["id"])
                        if (
                            event["id"] in previous_orders
                            and event["stock_order"] is None
                        ):
                            event["stock_order"] = next(
                                item["order"]
                                for item in known_events
                                if item["id"] == f"{self.entry.entry_id}:{event['id']}"
                            )
                        if event["stock_order"] is None:
                            event["stock_order"] = next_order
                            next_order += 1
            calculated = self.snapshot(candidate)
            candidate["revision"] += 1
            previous = {e["id"]: e for e in self.journal["events"]}
            changed = [e for e in events if e != previous.get(e["id"])]
            candidate["audit"].append(
                {
                    "revision": candidate["revision"],
                    "action": operation,
                    "at": dt_util.utcnow().isoformat(),
                    "actor": actor,
                    "before": [
                        deepcopy(previous[e["id"]])
                        for e in (
                            self.journal["events"]
                            if operation == "restore_backup"
                            else changed
                        )
                        if e["id"] in previous
                    ],
                    "after": deepcopy(changed),
                }
            )
            await self.store.async_save(candidate)
            self.journal = candidate
            if self.reserve:
                self.reserve.journals[self.entry.entry_id] = candidate
                for peer in self.reserve.ledgers.values():
                    peer.async_set_updated_data(
                        calculated if peer is self else peer.snapshot()
                    )
                    if peer is not self and peer.notifier:
                        self.hass.async_create_task(peer.notifier.async_check())
            else:
                self.async_set_updated_data(calculated)
        if self.notifier:
            self.hass.async_create_task(self.notifier.async_check())

    def export(self):
        return {
            "schema_version": 1,
            **deepcopy(self.journal),
            "summary": self.data,
            "name": self.entry.title,
            "season_month": self.entry.data.get("season_month", 7),
            "currency": self.entry.data.get("currency", "EUR"),
            "settings": self.settings,
            "notification_error": self.notifier.last_error if self.notifier else None,
        }
