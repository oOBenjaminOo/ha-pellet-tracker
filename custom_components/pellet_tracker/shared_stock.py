"""A shared reserve replays durable per-stove journals under one write lock."""

import asyncio
from copy import deepcopy

from homeassistant.helpers.storage import Store

from .const import DOMAIN


class SharedStock:
    """Keep deleted/unloaded members in the reserve's durable membership list."""

    def __init__(self, hass, identity):
        self.hass = hass
        self.identity = identity
        self.lock = asyncio.Lock()
        self.journals = {}
        self.ledgers = {}
        self.membership = Store(hass, 1, f"{DOMAIN}_stock.{identity}")

    async def load(self, entries):
        async with self.lock:
            saved = await self.membership.async_load() or {"members": []}
            members = sorted(set(saved["members"]) | {e.entry_id for e in entries})
            for identity in members:
                if identity not in self.journals:
                    journal = await Store(
                        self.hass, 1, f"{DOMAIN}.{identity}"
                    ).async_load()
                    self.journals[identity] = journal or {
                        "revision": 0,
                        "events": [],
                        "audit": [],
                    }
            if members != saved["members"]:
                await self.membership.async_save({"members": members})

    def events(self, identity, candidate):
        events = []
        for source, journal in sorted(self.journals.items()):
            journal = candidate if source == identity else journal
            for event in journal["events"]:
                events.append(
                    {
                        **deepcopy(event),
                        "id": f"{source}:{event['id']}",
                        "stove_id": source,
                        "order": event.get("stock_order", len(events)),
                    }
                )
        return events


async def reserve_for(hass, entry):
    """Load every journal before publishing any shared reserve sensor."""
    identity = entry.data.get("stock_source") or entry.entry_id
    entries = [
        e
        for e in hass.config_entries.async_entries(DOMAIN)
        if (e.data.get("stock_source") or e.entry_id) == identity
    ]
    pools = hass.data.setdefault(f"{DOMAIN}_stocks", {})
    pool = pools.setdefault(identity, SharedStock(hass, identity))
    await pool.load(entries)
    return pool
