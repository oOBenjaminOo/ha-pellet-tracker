"""A shared reserve replays durable per-stove journals under one write lock."""

import asyncio

from homeassistant.helpers.storage import Store

from .const import DOMAIN
from .model import calculate, decimal


def reserve_id(entry):
    return entry.data.get("stock_source") or entry.entry_id


class SharedStock:
    """Retain the journals and cutovers of archived reserve members."""

    def __init__(self, hass, identity):
        self.hass = hass
        self.identity = identity
        self.lock = asyncio.Lock()
        self.journals = {}
        self.ledgers = {}
        self.migrations = {}
        self.membership = Store(hass, 1, f"{DOMAIN}_stock.{identity}")

    async def load(self, entries):
        async with self.lock:
            saved = await self.membership.async_load() or {"members": []}
            active = {entry.entry_id: entry for entry in entries}
            members = sorted(
                identity
                for identity in set(saved["members"])
                | {
                    key
                    for key, entry in active.items()
                    if reserve_id(entry) == self.identity
                }
                if identity not in active
                or reserve_id(active[identity]) == self.identity
            )
            for identity in self.journals.keys() - set(members):
                del self.journals[identity]
            for identity in members:
                if identity not in self.journals:
                    journal = await Store(
                        self.hass, 1, f"{DOMAIN}.{identity}"
                    ).async_load()
                    if journal is None and identity not in active:
                        archive = await Store(
                            self.hass, 1, f"{DOMAIN}_recovery.{identity}"
                        ).async_load()
                        if archive and archive.get("reason") == "deleted_tracker":
                            journal = {
                                key: archive[key]
                                for key in ("events", "audit", "revision")
                            }
                    self.journals[identity] = journal or {
                        "revision": 0,
                        "events": [],
                        "audit": [],
                    }
            self.migrations = {
                identity: active[identity].data.get("stock_migration")
                if identity in active
                else saved.get("migrations", {}).get(identity)
                for identity in members
            }
            self.migrations = {
                key: value for key, value in self.migrations.items() if value
            }
            membership = {"members": members, "migrations": self.migrations}
            if membership != saved:
                await self.membership.async_save(membership)

    def events(self, identity, candidate):
        events = []
        for source, journal in sorted(self.journals.items()):
            journal = candidate if source == identity else journal
            for event in journal["events"]:
                events.append(
                    {
                        **event,
                        "id": f"{source}:{event['id']}",
                        "stove_id": source,
                        "order": event.get("stock_order", len(events)),
                    }
                )
        return events_with_migrations(events, self.migrations)


def events_with_migrations(events, migrations):
    """Keep old lots isolated until each confirmed stock count takes effect."""
    cutovers = sorted(migrations.items(), key=lambda item: item[1]["sequence"])
    for source, migration in cutovers:
        date = migration["date"]
        phase = migration["sequence"] * 2
        same_day = set(migration["same_day"])
        for event in events:
            if event["kind"] == "stock_migration":
                continue
            if event["date"] < date or (
                event["date"] == date and event["id"] in same_day
            ):
                if event.get("stove_id") == source:
                    event["stock_scope"] = source
                    event["stock_private"] = True
                if event.get("stove_id") == migration.get("private_target"):
                    event["stock_private"] = True
            elif event["date"] == date:
                event["stock_phase"] = phase + 1
        events.append(
            {
                "kind": "stock_migration",
                "id": f"migration:{source}",
                "source": source,
                "date": date,
                "quantity": migration["quantity"],
                "order": 0,
                "stock_phase": phase,
            }
        )
    return events


def migration_preview(source, target):
    """Check that the two loaded reserves can join without changing historical units."""
    if (
        not source
        or not target
        or not source.reserve
        or not target.reserve
        or source.reserve is target.reserve
        or len(source.reserve.journals) != 1
        or source.reserve.identity != source.entry.entry_id
        or target.reserve.identity != target.entry.entry_id
        or reserve_id(source.entry) != source.reserve.identity
        or reserve_id(target.entry) != target.reserve.identity
    ):
        raise ValueError("migration_unavailable")
    for field, default in (("currency", "EUR"), ("season_month", 7)):
        if source.entry.data.get(field, default) != target.entry.data.get(
            field, default
        ):
            raise ValueError("migration_units")
    stocks = (source.snapshot()["stock"], target.snapshot()["stock"])
    revisions = tuple(
        (identity, journal["revision"])
        for reserve in (source.reserve, target.reserve)
        for identity, journal in sorted(reserve.journals.items())
    )
    return source.today, stocks, revisions


async def migrate_reserve(source, target, preview, counted, settings):
    """Validate both histories before committing the attachment to the config entry."""
    reserves = sorted(
        (source.reserve, target.reserve), key=lambda reserve: reserve.identity
    )
    async with reserves[0].lock, reserves[1].lock:
        if migration_preview(source, target) != preview:
            raise ValueError("migration_changed")
        try:
            opening = decimal(round(counted, 4), 0)
        except (ValueError, OverflowError) as err:
            raise ValueError("migration_quantity") from err
        if counted != float(opening):
            raise ValueError("migration_quantity")
        date = preview[0]
        existing = target.reserve.events(None, None)
        incoming = source.reserve.events(None, None)
        # Rebuild once from raw events so virtual cutovers are never fed back into replay.
        merged = [
            {
                key: value
                for key, value in event.items()
                if key not in {"stock_scope", "stock_phase", "stock_private"}
            }
            for event in (*existing, *incoming)
            if event["kind"] != "stock_migration"
        ]
        migration = {
            "date": date,
            "quantity": str(opening),
            "private_target": target.entry.entry_id
            if len(target.reserve.journals) == 1
            else None,
            "sequence": 1
            + max(
                (m["sequence"] for m in target.reserve.migrations.values()), default=0
            ),
            "same_day": [event["id"] for event in merged if event["date"] == date],
        }
        migrations = {**target.reserve.migrations, source.entry.entry_id: migration}
        replay = events_with_migrations(merged, migrations)
        month = target.entry.data.get("season_month", 7)
        for identity in (*target.reserve.journals, source.entry.entry_id):
            calculate(replay, date, month, stove_id=identity)
        source.hass.config_entries.async_update_entry(
            source.entry,
            data={
                **source.entry.data,
                "stock_source": target.entry.entry_id,
                "stock_migration": migration,
            },
            options=settings,
        )
        target.reserve.journals[source.entry.entry_id] = source.journal
        target.reserve.migrations = migrations
        for ledger in target.reserve.ledgers.values():
            ledger.async_set_updated_data(ledger.snapshot())


async def reserve_for(hass, entry):
    """Load every journal before publishing any shared reserve sensor."""
    identity = reserve_id(entry)
    entries = hass.config_entries.async_entries(DOMAIN)
    pools = hass.data.setdefault(f"{DOMAIN}_stocks", {})
    pool = pools.setdefault(identity, SharedStock(hass, identity))
    await pool.load(entries)
    return pool
