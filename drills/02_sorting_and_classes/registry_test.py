"""DRILLS 02, registry — tests. Run:  python registry_test.py"""

import unittest

from registry import Registry


class Level1(unittest.TestCase):
    def setUp(self):
        self.r = Registry()

    def test_1_add_and_get(self):
        self.assertTrue(self.r.add("a", "Bolt", 5))
        self.assertEqual(self.r.get("a"), {"name": "Bolt", "qty": 5})

    def test_1_add_duplicate(self):
        self.r.add("a", "Bolt", 5)
        self.assertFalse(self.r.add("a", "Nut", 99))
        self.assertEqual(self.r.get("a"), {"name": "Bolt", "qty": 5})

    def test_1_get_unknown(self):
        self.assertIsNone(self.r.get("nope"))

    def test_1_set_qty(self):
        self.r.add("a", "Bolt", 5)
        self.assertTrue(self.r.set_qty("a", 12))
        self.assertEqual(self.r.get("a"), {"name": "Bolt", "qty": 12})
        self.assertFalse(self.r.set_qty("nope", 1))

    def test_1_remove(self):
        self.r.add("a", "Bolt", 5)
        self.assertTrue(self.r.remove("a"))
        self.assertIsNone(self.r.get("a"))
        self.assertFalse(self.r.remove("a"))


class Level2(unittest.TestCase):
    def setUp(self):
        self.r = Registry()
        self.r.add("c", "Bolt-M4", 5)
        self.r.add("b", "Bolt-M3", 9)
        self.r.add("a", "Nut", 5)

    def test_2_top_with_ties(self):
        self.assertEqual(self.r.top(2), ["b", "a"])
        self.assertEqual(self.r.top(9), ["b", "a", "c"])
        self.assertEqual(self.r.top(0), [])

    def test_2_top_empty(self):
        self.assertEqual(Registry().top(3), [])

    def test_2_find_by_name(self):
        self.assertEqual(self.r.find("Bolt"), ["b", "c"])
        self.assertEqual(self.r.find("Bolt-M4"), ["c"])
        self.assertEqual(self.r.find("Screw"), [])

    def test_2_find_reflects_changes(self):
        self.r.set_qty("c", 100)
        self.assertEqual(self.r.find("Bolt"), ["c", "b"])


class Level3(unittest.TestCase):
    def setUp(self):
        self.r = Registry()

    def test_3_snapshot_count(self):
        self.r.add("a", "Bolt", 5)
        self.r.add("b", "Nut", 7)
        self.assertEqual(self.r.snapshot(), 2)

    def test_3_restore_without_snapshot(self):
        self.r.add("a", "Bolt", 5)
        self.assertFalse(self.r.restore())
        self.assertEqual(self.r.get("a"), {"name": "Bolt", "qty": 5})

    def test_3_restore_undoes_adds_and_removes(self):
        self.r.add("a", "Bolt", 5)
        self.r.snapshot()
        self.r.add("b", "Nut", 7)
        self.r.remove("a")
        self.assertTrue(self.r.restore())
        self.assertEqual(self.r.get("a"), {"name": "Bolt", "qty": 5})
        self.assertIsNone(self.r.get("b"))

    def test_3_snapshot_shares_no_references(self):
        # THE IMPORTANT TEST. A shallow copy fails it.
        self.r.add("a", "Bolt", 5)
        self.r.snapshot()
        self.r.set_qty("a", 999)          # modify the live state
        self.assertTrue(self.r.restore())
        self.assertEqual(self.r.get("a")["qty"], 5)

    def test_3_restore_is_repeatable(self):
        self.r.add("a", "Bolt", 5)
        self.r.snapshot()
        self.r.set_qty("a", 999)
        self.assertTrue(self.r.restore())
        self.assertEqual(self.r.get("a")["qty"], 5)
        self.r.set_qty("a", 111)
        self.assertTrue(self.r.restore())   # the snapshot is still there
        self.assertEqual(self.r.get("a")["qty"], 5)

    def test_3_snapshot_replaces_previous(self):
        self.r.add("a", "Bolt", 1)
        self.r.snapshot()
        self.r.set_qty("a", 50)
        self.r.snapshot()                   # discards the first one
        self.r.set_qty("a", 999)
        self.r.restore()
        self.assertEqual(self.r.get("a")["qty"], 50)


if __name__ == "__main__":
    unittest.main(verbosity=2)
