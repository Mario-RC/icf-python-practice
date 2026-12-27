"""Reference solution for MOCK 1. Do NOT open it until the 90 minutes are up.

To use it: copy it into `mock1_inventory.py` and run the tests.
Design note: a single dict of items, each item a mutable dict (not a tuple), and
a `_live()` helper that centralises the expiry logic. That level 1 decision is
what makes levels 3 and 5 cheap.
"""


class InventoryManager:
    def __init__(self):
        # item_id -> {"name": str, "expires_at": int|None, "stock": {warehouse: qty}}
        self.items = {}
        # backup_ts -> {item_id: {"name":, "remaining": int|None, "stock": {}}}
        self.backups = {}

    # --- central helper: single source of truth for "exists and is alive" ---
    def _live(self, timestamp, item_id):
        it = self.items.get(item_id)
        if it is None:
            return None
        if it["expires_at"] is not None and it["expires_at"] <= timestamp:
            return None
        return it

    # --- level 1 (+ the ttl from level 3) ---
    def add_item(self, timestamp, item_id, name, qty, ttl=None):
        if self._live(timestamp, item_id) is not None:
            return False
        self.items[item_id] = {
            "name": name,
            "expires_at": None if ttl is None else timestamp + ttl,
            "stock": {"MAIN": qty},
        }
        return True

    def get_qty(self, timestamp, item_id):
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        return sum(it["stock"].values())

    def add_stock(self, timestamp, item_id, qty):
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        it["stock"]["MAIN"] = it["stock"].get("MAIN", 0) + qty
        return sum(it["stock"].values())

    # --- level 2 ---
    def qty_at(self, timestamp, item_id, warehouse):
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        return it["stock"].get(warehouse, 0)

    def move(self, timestamp, item_id, qty, src, dst):
        it = self._live(timestamp, item_id)
        if it is None or qty <= 0:
            return False
        if it["stock"].get(src, 0) < qty:
            return False
        it["stock"][src] -= qty
        it["stock"][dst] = it["stock"].get(dst, 0) + qty
        return True

    # --- level 4 ---
    def _live_totals(self, timestamp):
        out = []
        for item_id in self.items:
            it = self._live(timestamp, item_id)
            if it is not None:
                out.append((item_id, sum(it["stock"].values()), it["name"]))
        return out

    def top_items(self, timestamp, k):
        rows = self._live_totals(timestamp)
        rows.sort(key=lambda r: (-r[1], r[0]))
        return [r[0] for r in rows[:k]]

    def find(self, timestamp, prefix):
        rows = [r for r in self._live_totals(timestamp) if r[2].startswith(prefix)]
        rows.sort(key=lambda r: (-r[1], r[0]))
        return [r[0] for r in rows]

    # --- level 5 ---
    def backup(self, timestamp):
        snap = {}
        for item_id in self.items:
            it = self._live(timestamp, item_id)
            if it is None:
                continue
            exp = it["expires_at"]
            snap[item_id] = {
                "name": it["name"],
                "remaining": None if exp is None else exp - timestamp,
                "stock": dict(it["stock"]),
            }
        self.backups[timestamp] = snap
        return len(snap)

    def restore(self, timestamp, backup_ts):
        snap = self.backups.get(backup_ts)
        if snap is None:
            return False
        self.items = {}
        for item_id, saved in snap.items():
            rem = saved["remaining"]
            self.items[item_id] = {
                "name": saved["name"],
                "expires_at": None if rem is None else timestamp + rem,
                "stock": dict(saved["stock"]),
            }
        return True
