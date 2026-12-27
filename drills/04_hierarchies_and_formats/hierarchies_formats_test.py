"""DRILLS 04 — tests. Run:  python hierarchies_formats_test.py"""

import unittest

import hierarchies_formats as m
from hierarchies_formats import UndoStack


class Hierarchies(unittest.TestCase):

    FILES = {"/docs/a.txt": 100, "/docs/x/b.txt": 50, "/photos/c.jpg": 300}

    def test_1_split_parent(self):
        self.assertEqual(m.split_parent("/docs/2026/a.txt"), ("/docs/2026", "a.txt"))
        self.assertEqual(m.split_parent("/a.txt"), ("", "a.txt"))

    def test_2_ancestors(self):
        self.assertEqual(m.ancestors("/docs/2026/a.txt"), ["/docs", "/docs/2026"])
        self.assertEqual(m.ancestors("/a.txt"), [])

    def test_3_in_folder(self):
        self.assertTrue(m.in_folder("/docs/a.txt", "/docs"))
        self.assertTrue(m.in_folder("/docs/2026/a.txt", "/docs"))
        self.assertFalse(m.in_folder("/docs2/a.txt", "/docs"))
        self.assertFalse(m.in_folder("/docs", "/docs"))

    def test_4_folder_size(self):
        self.assertEqual(m.folder_size(self.FILES, "/docs"), 150)
        self.assertEqual(m.folder_size(self.FILES, "/docs/x"), 50)
        self.assertEqual(m.folder_size(self.FILES, "/zzz"), 0)
        self.assertEqual(m.folder_size({}, "/docs"), 0)

    def test_5_sizes_by_folder(self):
        self.assertEqual(m.sizes_by_folder({"/docs/a.txt": 100, "/docs/x/b.txt": 50}),
                         {"/docs": 150, "/docs/x": 50})
        self.assertEqual(m.sizes_by_folder({"/a.txt": 5}), {})
        self.assertEqual(m.sizes_by_folder({}), {})

    def test_6_largest_folders(self):
        files = {"/a/f.txt": 100, "/b/f.txt": 100, "/b/x/f.txt": 5}
        self.assertEqual(m.largest_folders(files, 2), ["/b", "/a"])
        self.assertEqual(m.largest_folders(files, 9), ["/b", "/a", "/b/x"])
        self.assertEqual(m.largest_folders(files, 0), [])


class Formats(unittest.TestCase):

    def test_7_parse_csv(self):
        self.assertEqual(m.parse_csv("name,qty\nBolt,5\nNut,12"),
                         [{"name": "Bolt", "qty": "5"},
                          {"name": "Nut", "qty": "12"}])
        self.assertEqual(m.parse_csv("name,qty"), [])

    def test_8_to_csv(self):
        self.assertEqual(m.to_csv([{"name": "Bolt", "qty": 5}], ["name", "qty"]),
                         "name,qty\nBolt,5")
        self.assertEqual(m.to_csv([], ["name"]), "name")

    def test_8_roundtrip(self):
        text = "name,qty\nBolt,5\nNut,12"
        self.assertEqual(m.to_csv(m.parse_csv(text), ["name", "qty"]), text)

    def test_9_sum_by(self):
        rows = [{"r": "n", "v": 100}, {"r": "s", "v": 200}, {"r": "n", "v": 50}]
        self.assertEqual(m.sum_by(rows, "r", "v"), {"n": 150, "s": 200})
        self.assertEqual(m.sum_by([], "r", "v"), {})


class StacksAndQueues(unittest.TestCase):

    def test_10_balanced(self):
        self.assertTrue(m.balanced("a(b[c]d)e"))
        self.assertTrue(m.balanced(""))
        self.assertTrue(m.balanced("{[()]}"))
        self.assertFalse(m.balanced("([)]"))
        self.assertFalse(m.balanced("("))
        self.assertFalse(m.balanced(")("))

    def test_11_undo_stack(self):
        u = UndoStack("v0")
        self.assertEqual(u.get(), "v0")
        u.set("v1")
        u.set("v2")
        self.assertEqual(u.get(), "v2")
        self.assertTrue(u.undo())
        self.assertEqual(u.get(), "v1")
        self.assertTrue(u.undo())
        self.assertEqual(u.get(), "v0")
        self.assertFalse(u.undo())
        self.assertEqual(u.get(), "v0")

    def test_12_recent_events(self):
        ev = [(1, "a"), (5, "b"), (9, "c")]
        self.assertEqual(m.recent_events(ev, 5, 10), ["b", "c"])
        self.assertEqual(m.recent_events(ev, 100, 10), ["a", "b", "c"])
        self.assertEqual(m.recent_events([(1, "a")], 0, 1), ["a"])
        self.assertEqual(m.recent_events([], 5, 10), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
