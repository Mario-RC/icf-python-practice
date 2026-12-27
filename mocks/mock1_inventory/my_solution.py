# MOCK 1 — write your implementation here. Timer: 90:00.
# Before writing anything: read all 5 levels in mock1_test_inventory.py (5 min max).
# Run:  python -m unittest mock1_test_inventory.py -v


class InventoryManager:
    def __init__(self):
        self.items = {}
        self.backups = {}
    
    def _live(self, timestamp, item_id):
        it = self.items.get(item_id)
        if it is None:
            return None
        if it["expiration_at"] is not None and timestamp >= it["expiration_at"]:
            return None
        return it


    def add_item(self, timestamp, item_id, name, qty, ttl=None) -> bool:
        """
        Creates the item with `qty` units in warehouse "MAIN".
        True if created; False if a live item with that id already exists.
        If `ttl` is an int, the item expires at `timestamp + ttl`.
        At the exact instant `timestamp + ttl` the item is NO LONGER alive.
        If `ttl` is None, the item never expires.
        An expired item behaves in ALL operations as if it did not exist (and its id can be reused with add_item).
        `add_stock` does NOT extend expiry.
        """
        it = self._live(timestamp, item_id)
        if it is not None:
            return False
        self.items[item_id] = {
            "name": name,
            "stock": {"MAIN": qty},
            "expiration_at": None if ttl is None else timestamp + ttl
        }
        return True


    def get_qty(self, timestamp, item_id) -> int | None:
        """
        Total stock of the item (sum across all warehouses). None if it does not exist.
        """
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        return sum(it["stock"].values())


    def add_stock(self, timestamp, item_id, qty) -> int | None:
        """
        Adds `qty` to warehouse "MAIN". Returns the new total. None if it does not exist.
        """
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        it["stock"]["MAIN"] = it["stock"].get("MAIN", 0) + qty
        return sum(it["stock"].values())


    def qty_at(self, timestamp, item_id, warehouse) -> int | None:
        """
        Stock of the item in that warehouse.
        0 if the warehouse holds no stock of that item.
        None if the item does not exist.
        """
        it = self._live(timestamp, item_id)
        if it is None:
            return None
        return it["stock"].get(warehouse, 0)


    def move(self, timestamp, item_id, qty, src, dst) -> bool:
        """
        Moves `qty` units from `src` to `dst`.
        False if the item does not exist, if qty <= 0, or if `src` does not hold enough stock.
        When it returns False the state does NOT change.
        """
        it = self._live(timestamp, item_id)
        if it is None or qty <= 0:
            return False
        if it["stock"].get(src, 0) < qty:
            return False
        it["stock"][src] -= qty
        it["stock"][dst] = it["stock"].get(dst, 0) + qty
        return True


    def _live_totals(self, timestamp):
        out = []
        for item_id in self.items:
            it = self._live(timestamp, item_id)
            if it is not None:
                out.append([item_id, sum(it["stock"].values()), it["name"]])
        return out


    def top_items(self, timestamp, k) -> list[str]:
        """
        The ids of the k LIVE items with the highest total stock, sorted by stock
        descending and, on ties, by id ascending (lexicographic).
        If there are fewer than k live items, returns all of them.
        """
        it = self._live_totals(timestamp)
        filter = sorted(it, key=lambda i: (-i[1], i[0]))
        return [it_id[0] for it_id in filter[:k]]


    def find(self, timestamp, prefix) -> list[str]:
        """
        Ids of the LIVE items whose NAME starts with `prefix`, in the same
        order as top_items. Empty list if there are no matches.
        """
        it = self._live_totals(timestamp)
        it_prefix = [it_id for it_id in it if it_id[2].startswith(prefix)]
        filter = sorted(it_prefix, key=lambda i: (-i[1], i[0]))
        return [it_id[0] for it_id in filter]


    def backup(self, timestamp) -> int:
        """
        Saves a snapshot of the live items and returns how many were saved.
        There may be several backups, identified by their timestamp.
        """
        snap = {}
        for item_id in self.items:
            it = self._live(timestamp, item_id)
            if it is not None:
                exp = it["expiration_at"]
                snap[item_id] = {
                    "name": it["name"],
                    "stock": dict(it["stock"]),
                    "expiration_at": None if exp is None else exp - timestamp
                }
        self.backups[timestamp] = snap
        return len(snap)


    def restore(self, timestamp, backup_ts) -> bool:
        """
        Restores the snapshot taken exactly at `backup_ts`.
        False if no backup exists at that timestamp (and nothing changes).
        After restoring, the state is EXACTLY as it was in the backup, with
        one exception: the remaining TTL is recomputed from `timestamp`. That is,
        if an item had R units of lifetime left at backup time, after the
        restore it expires at `timestamp + R`.
        Items with no expiry still have no expiry.
        """
        snap = self.backups.get(backup_ts)
        if snap is None:
            return False
        self.items = {}
        for item_id, values in snap.items():
            exp = values["expiration_at"]
            self.items[item_id] = {
                "name": values["name"],
                "stock": dict(values["stock"]),
                "expiration_at": None if exp is None else exp + timestamp
            }
        return True
