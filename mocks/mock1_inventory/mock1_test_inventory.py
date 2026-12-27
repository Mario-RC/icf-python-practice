"""
MOCK 1 — Industry Coding Framework (90 min)
===========================================
Implement the `InventoryManager` class in `mock1_inventory.py` (same directory).
Run:  python -m unittest mock1_test_inventory.py -v

RULES
  - 90 minutes, visible timer. No autocomplete, no AI, no Google.
  - Only https://docs.python.org/3/ allowed.
  - The tests are the source of truth. When the spec is ambiguous, the test wins.
  - Read ALL FIVE LEVELS before writing a single line.

SPEC
----
An in-memory inventory manager. Every operation takes a `timestamp` (int,
non-decreasing in the tests). An item has: an id, a name, an optional expiry and
stock spread across warehouses.

LEVEL 1 — items and stock
  add_item(timestamp, item_id, name, qty) -> bool
      Creates the item with `qty` units in warehouse "MAIN".
      True if created; False if a live item with that id already exists.
  get_qty(timestamp, item_id) -> int | None
      Total stock of the item (sum across all warehouses). None if it does not
      exist.
  add_stock(timestamp, item_id, qty) -> int | None
      Adds `qty` to warehouse "MAIN". Returns the new total. None if the item
      does not exist.

LEVEL 2 — warehouses
  qty_at(timestamp, item_id, warehouse) -> int | None
      Stock of the item in that warehouse. 0 if the warehouse holds no stock of
      that item. None if the item does not exist.
  move(timestamp, item_id, qty, src, dst) -> bool
      Moves `qty` units from `src` to `dst`. False if the item does not exist,
      if qty <= 0, or if `src` does not hold enough stock. When it returns False
      the state does NOT change.

LEVEL 3 — expiry (TTL)
  add_item(timestamp, item_id, name, qty, ttl=None) -> bool
      If `ttl` is an int, the item expires at `timestamp + ttl`. At the exact
      instant `timestamp + ttl` the item is NO LONGER alive.
      If `ttl` is None, the item never expires.
      An expired item behaves in ALL operations as if it did not exist
      (and its id can be reused with add_item).
      `add_stock` does NOT extend expiry.

LEVEL 4 — queries
  top_items(timestamp, k) -> list[str]
      The ids of the k LIVE items with the highest total stock, sorted by stock
      descending and, on ties, by id ascending (lexicographic).
      If there are fewer than k live items, returns all of them.
  find(timestamp, prefix) -> list[str]
      Ids of the LIVE items whose NAME starts with `prefix`, in the same order
      as top_items. Empty list if there are no matches.

LEVEL 5 — backup and restore
  backup(timestamp) -> int
      Saves a snapshot of the live items and returns how many were saved.
      There may be several backups, identified by their timestamp.
  restore(timestamp, backup_ts) -> bool
      Restores the snapshot taken exactly at `backup_ts`.
      False if no backup exists at that timestamp (and nothing changes).
      After restoring, the state is EXACTLY as it was in the backup, with one
      exception: the remaining TTL is recomputed from `timestamp`. That is, if
      an item had R units of lifetime left at backup time, after the restore it
      expires at `timestamp + R`.
      Items with no expiry still have no expiry.
"""

import unittest

from mock1_inventory import InventoryManager


class Level1(unittest.TestCase):
    def setUp(self):
        self.inv = InventoryManager()

    def test_add_and_get(self):
        self.assertTrue(self.inv.add_item(1, "a", "Bolt", 5))
        self.assertEqual(self.inv.get_qty(2, "a"), 5)

    def test_duplicate_id_rejected(self):
        self.assertTrue(self.inv.add_item(1, "a", "Bolt", 5))
        self.assertFalse(self.inv.add_item(2, "a", "Nut", 99))
        self.assertEqual(self.inv.get_qty(3, "a"), 5)

    def test_unknown_item(self):
        self.assertIsNone(self.inv.get_qty(1, "zz"))
        self.assertIsNone(self.inv.add_stock(1, "zz", 3))

    def test_add_stock(self):
        self.inv.add_item(1, "a", "Bolt", 5)
        self.assertEqual(self.inv.add_stock(3, "a", 4), 9)
        self.assertEqual(self.inv.get_qty(4, "a"), 9)


class Level2(unittest.TestCase):
    def setUp(self):
        self.inv = InventoryManager()
        self.inv.add_item(1, "a", "Bolt", 5)

    def test_qty_at(self):
        self.assertEqual(self.inv.qty_at(2, "a", "MAIN"), 5)
        self.assertEqual(self.inv.qty_at(2, "a", "B"), 0)
        self.assertIsNone(self.inv.qty_at(2, "zz", "MAIN"))

    def test_move_ok(self):
        self.assertTrue(self.inv.move(3, "a", 2, "MAIN", "B"))
        self.assertEqual(self.inv.qty_at(4, "a", "MAIN"), 3)
        self.assertEqual(self.inv.qty_at(4, "a", "B"), 2)
        self.assertEqual(self.inv.get_qty(4, "a"), 5)

    def test_move_insufficient_leaves_state_intact(self):
        self.assertFalse(self.inv.move(3, "a", 99, "MAIN", "B"))
        self.assertEqual(self.inv.qty_at(4, "a", "MAIN"), 5)
        self.assertEqual(self.inv.qty_at(4, "a", "B"), 0)

    def test_move_invalid_args(self):
        self.assertFalse(self.inv.move(3, "zz", 1, "MAIN", "B"))
        self.assertFalse(self.inv.move(3, "a", 0, "MAIN", "B"))
        self.assertFalse(self.inv.move(3, "a", -2, "MAIN", "B"))

    def test_move_chain(self):
        self.inv.move(3, "a", 5, "MAIN", "B")
        self.assertEqual(self.inv.qty_at(4, "a", "MAIN"), 0)
        self.assertTrue(self.inv.move(5, "a", 5, "B", "C"))
        self.assertEqual(self.inv.qty_at(6, "a", "C"), 5)


class Level3(unittest.TestCase):
    def setUp(self):
        self.inv = InventoryManager()

    def test_ttl_expiry_boundary(self):
        self.inv.add_item(1, "a", "Milk", 5, ttl=10)
        self.assertEqual(self.inv.get_qty(10, "a"), 5)
        self.assertIsNone(self.inv.get_qty(11, "a"))

    def test_no_ttl_never_expires(self):
        self.inv.add_item(1, "b", "Bolt", 2)
        self.assertEqual(self.inv.get_qty(10**6, "b"), 2)

    def test_add_stock_does_not_extend_ttl(self):
        self.inv.add_item(1, "a", "Milk", 5, ttl=10)
        self.assertEqual(self.inv.add_stock(5, "a", 5), 10)
        self.assertIsNone(self.inv.get_qty(11, "a"))

    def test_expired_id_can_be_reused(self):
        self.inv.add_item(1, "a", "Milk", 5, ttl=10)
        self.assertTrue(self.inv.add_item(20, "a", "Milk2", 1, ttl=5))
        self.assertEqual(self.inv.get_qty(21, "a"), 1)
        self.assertIsNone(self.inv.get_qty(25, "a"))

    def test_expired_item_rejects_operations(self):
        self.inv.add_item(1, "a", "Milk", 5, ttl=10)
        self.assertFalse(self.inv.move(11, "a", 1, "MAIN", "B"))
        self.assertIsNone(self.inv.qty_at(11, "a", "MAIN"))
        self.assertIsNone(self.inv.add_stock(11, "a", 1))


class Level4(unittest.TestCase):
    def setUp(self):
        self.inv = InventoryManager()
        self.inv.add_item(1, "c", "Bolt-M4", 5)
        self.inv.add_item(1, "b", "Bolt-M3", 9)
        self.inv.add_item(1, "a", "Nut", 5)

    def test_top_items_order_and_ties(self):
        self.assertEqual(self.inv.top_items(2, 2), ["b", "a"])
        self.assertEqual(self.inv.top_items(2, 5), ["b", "a", "c"])

    def test_top_items_excludes_expired(self):
        self.inv.add_item(2, "d", "Milk", 100, ttl=3)
        self.assertEqual(self.inv.top_items(3, 1), ["d"])
        self.assertEqual(self.inv.top_items(5, 1), ["b"])

    def test_top_items_zero(self):
        self.assertEqual(self.inv.top_items(2, 0), [])

    def test_find_prefix(self):
        self.assertEqual(self.inv.find(2, "Bolt"), ["b", "c"])
        self.assertEqual(self.inv.find(2, "Bolt-M4"), ["c"])
        self.assertEqual(self.inv.find(2, "Screw"), [])

    def test_find_ignores_expired_and_uses_stock_after_moves(self):
        self.inv.add_item(2, "d", "Bolt-M5", 50, ttl=2)
        self.assertEqual(self.inv.find(3, "Bolt"), ["d", "b", "c"])
        self.assertEqual(self.inv.find(4, "Bolt"), ["b", "c"])
        self.inv.move(5, "c", 5, "MAIN", "B")
        self.assertEqual(self.inv.find(6, "Bolt"), ["b", "c"])


class Level5(unittest.TestCase):
    def setUp(self):
        self.inv = InventoryManager()

    def test_backup_counts_live_items_only(self):
        self.inv.add_item(1, "a", "Bolt", 5)
        self.inv.add_item(1, "b", "Milk", 5, ttl=3)
        self.assertEqual(self.inv.backup(2), 2)
        self.assertEqual(self.inv.backup(4), 1)

    def test_restore_unknown_backup(self):
        self.inv.add_item(1, "a", "Bolt", 5)
        self.assertFalse(self.inv.restore(10, 7))
        self.assertEqual(self.inv.get_qty(11, "a"), 5)

    def test_restore_drops_newer_items_and_stock(self):
        self.inv.add_item(1, "a", "Bolt", 5)
        self.inv.backup(2)
        self.inv.add_item(3, "b", "Nut", 7)
        self.inv.add_stock(3, "a", 100)
        self.assertTrue(self.inv.restore(4, 2))
        self.assertEqual(self.inv.get_qty(5, "a"), 5)
        self.assertIsNone(self.inv.get_qty(5, "b"))

    def test_restore_shifts_remaining_ttl(self):
        self.inv.add_item(1, "a", "Milk", 5, ttl=100)  # expires at 101
        self.inv.backup(50)                            # 51 left
        self.assertTrue(self.inv.restore(200, 50))     # expires at 251
        self.assertEqual(self.inv.get_qty(250, "a"), 5)
        self.assertIsNone(self.inv.get_qty(251, "a"))

    def test_restore_keeps_warehouses_and_non_expiring(self):
        self.inv.add_item(1, "a", "Bolt", 5)
        self.inv.move(2, "a", 2, "MAIN", "B")
        self.inv.backup(3)
        self.inv.move(4, "a", 3, "MAIN", "C")
        self.assertTrue(self.inv.restore(500, 3))
        self.assertEqual(self.inv.qty_at(501, "a", "MAIN"), 3)
        self.assertEqual(self.inv.qty_at(501, "a", "B"), 2)
        self.assertEqual(self.inv.qty_at(501, "a", "C"), 0)
        self.assertEqual(self.inv.get_qty(10**6, "a"), 5)

    def test_multiple_backups_are_independent(self):
        self.inv.add_item(1, "a", "Bolt", 1)
        self.inv.backup(2)
        self.inv.add_stock(3, "a", 10)
        self.inv.backup(4)
        self.assertTrue(self.inv.restore(5, 2))
        self.assertEqual(self.inv.get_qty(6, "a"), 1)
        self.assertTrue(self.inv.restore(7, 4))
        self.assertEqual(self.inv.get_qty(8, "a"), 11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
