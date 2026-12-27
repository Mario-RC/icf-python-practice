"""
DRILLS 02 — CLASSES, STATE AND COPIES

Check:  python registry_test.py

These aren't standalone drills: it's a miniature ICF with three levels. It
bridges the gap between the isolated exercises and a full mock.

What it trains:
  - keeping state in self (level 1)
  - sorting with a tie-breaker (level 2)
  - copying without sharing references (level 3)

TIMER: level 1 in 8 min, level 2 in 8 min, level 3 in 12 min.
Run the tests after finishing EACH level, not at the end.
"""


class Registry:
    """
    A registry of items. Each item has a unique key, a name and a quantity.
    """

    def __init__(self):
        """
        State goes here. Decide which structure you need BEFORE writing: the
        operations receive a key, so check the decision table.
        Level 3 will ask you to save a complete copy of the state: keep that
        in mind when choosing.
        """
        # TODO: implement this method
        pass

    # =========================================================================
    # LEVEL 1 — adding, reading and removing
    # =========================================================================

    def add(self, key, name, qty):
        """
        Registers an item.

        :param key: str   -- unique identifier
        :param name: str  -- descriptive name
        :param qty: int   -- quantity
        :return: True if it was registered.
                 False if an item with that key already existed (in which case
                 NOTHING is modified).

        Example:
            add("a", "Bolt", 5)   ->  True
            add("a", "Nut", 99)   ->  False, and "a" is still Bolt with 5
        """
        # TODO: implement this method
        pass

    def get(self, key):
        """
        Returns the item as a dict with exactly two keys: "name" and "qty".

        :param key: str
        :return: dict | None   -- None if the key doesn't exist

        Example:
            get("a")     ->  {"name": "Bolt", "qty": 5}
            get("nope")  ->  None
        """
        # TODO: implement this method
        pass

    def set_qty(self, key, qty):
        """
        Changes the quantity of an existing item.

        :param key: str
        :param qty: int
        :return: True if it was changed, False if the key doesn't exist

        Example:
            set_qty("a", 12)     ->  True
            set_qty("nope", 12)  ->  False
        """
        # TODO: implement this method
        pass

    def remove(self, key):
        """
        Removes an item.

        :param key: str
        :return: True if it was deleted, False if it didn't exist
        """
        # TODO: implement this method
        pass

    # =========================================================================
    # LEVEL 2 — sorted queries
    # =========================================================================

    def top(self, k):
        """
        The keys of the k items with the HIGHEST quantity.
        Order: quantity descending; on ties, key in ascending alphabetical order.
        If there are fewer than k items, returns all of them.

        :param k: int
        :return: list[str]

        Example:
            items: a=5, b=9, c=5
            top(2)  ->  ["b", "a"]
            top(9)  ->  ["b", "a", "c"]
            top(0)  ->  []
        """
        # TODO: implement this method
        pass

    def find(self, prefix):
        """
        The keys of the items whose NAME (not the key) starts with `prefix`.
        Same order as top(): quantity descending, key ascending.

        :param prefix: str
        :return: list[str]   -- empty list if nothing matches

        Example:
            a="Bolt-M4"(5), b="Bolt-M3"(9), c="Nut"(5)
            find("Bolt")   ->  ["b", "a"]
            find("Screw")  ->  []
        """
        # TODO: implement this method
        pass

    # =========================================================================
    # LEVEL 3 — snapshot and restore
    # =========================================================================

    def snapshot(self):
        """
        Saves a copy of the current state. Only the LATEST snapshot is kept:
        calling it again discards the previous one.

        :return: int  -- how many items were saved

        WATCH OUT. This is where almost everyone fails, and it's level 5 of the
        mocks. If you make a shallow copy, the copy and the live state will
        keep sharing the same inner dicts, and any later change will leak into
        the snapshot.
        The test test_3_snapshot_shares_no_references checks this.
        """
        # TODO: implement this method
        pass

    def restore(self):
        """
        Puts the state back exactly as it was in the latest snapshot: items
        added afterwards disappear, deleted ones come back, and modified
        quantities return to their old value.

        The snapshot is NOT consumed: it can be restored several times in a row.

        :return: True if it was restored.
                 False if snapshot() was never called (and nothing changes).
        """
        # TODO: implement this method
        pass
