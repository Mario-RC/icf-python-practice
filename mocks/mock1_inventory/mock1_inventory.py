# MOCK 1 — write your implementation here. Timer: 90:00.
# Before writing anything: read all 5 levels in mock1_test_inventory.py (5 min max).
# Run:  python -m unittest mock1_test_inventory.py -v


class InventoryManager:
    def __init__(self):
        # TODO: implement this method
        pass

    def add_item(self, timestamp, item_id, name, qty, ttl=None) -> bool:
        """
        Creates the item with `qty` units in warehouse "MAIN".
        Returns True if created; False if a LIVE item with that id already exists.

        If `ttl` is an int, the item expires at `timestamp + ttl`.
        At the exact instant `timestamp + ttl` the item is NO LONGER alive.
        If `ttl` is None, the item never expires.
        An expired item behaves in ALL operations as if it did not exist
        (and its id can be reused with add_item).
        `add_stock` does NOT extend expiry.
        """
        # TODO: implement this method
        pass

    def get_qty(self, timestamp, item_id) -> int | None:
        """
        Total stock of the item (sum across all warehouses).
        None if the item does not exist.
        """
        # TODO: implement this method
        pass

    def add_stock(self, timestamp, item_id, qty) -> int | None:
        """
        Adds `qty` to warehouse "MAIN". Returns the new total.
        None if the item does not exist.
        """
        # TODO: implement this method
        pass

    def qty_at(self, timestamp, item_id, warehouse) -> int | None:
        """
        Stock of the item in that warehouse.
        0 if the warehouse holds no stock of that item.
        None if the item does not exist.
        """
        # TODO: implement this method
        pass

    def move(self, timestamp, item_id, qty, src, dst) -> bool:
        """
        Moves `qty` units from `src` to `dst`.
        Returns False if the item does not exist, if qty <= 0, or if `src`
        does not hold enough stock. When returning False the state does NOT change.
        """
        # TODO: implement this method
        pass

    def top_items(self, timestamp, k) -> list[str]:
        """
        The ids of the k LIVE items with the highest total stock, sorted by
        stock descending and, on ties, by id ascending (lexicographic).
        If there are fewer than k live items, returns all of them.
        """
        # TODO: implement this method
        pass

    def find(self, timestamp, prefix) -> list[str]:
        """
        Ids of the LIVE items whose NAME starts with `prefix`, using the same
        ordering criterion as top_items. Empty list if there are no matches.
        """
        # TODO: implement this method
        pass

    def backup(self, timestamp) -> int:
        """
        Saves a snapshot of the live items and returns how many were saved.
        There may be several backups, identified by their timestamp.
        """
        # TODO: implement this method
        pass

    def restore(self, timestamp, backup_ts) -> bool:
        """
        Restores the snapshot taken exactly at `backup_ts`.
        Returns False if no backup exists at that timestamp (and nothing changes).

        On restore the state is EXACTLY as it was in the backup, with one
        exception: the remaining TTL is recomputed from `timestamp`. That is,
        if an item had R units of lifetime left at backup time, after the
        restore it expires at `timestamp + R`.
        Items with no expiry still have no expiry.
        """
        # TODO: implement this method
        pass
