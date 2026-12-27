"""DRILLS 03 — tests. Run:  python strings_ttl_test.py"""

import unittest

import strings_ttl as m
from strings_ttl import Cache


class Strings(unittest.TestCase):

    def test_1_split_path(self):
        self.assertEqual(m.split_path("/a/b/file.txt"), ("/a/b", "file", "txt"))
        self.assertEqual(m.split_path("/x.tar.gz"), ("", "x.tar", "gz"))

    def test_2_filter_prefix(self):
        self.assertEqual(m.filter_prefix(["Bolt-M3", "Nut", "Bolt-M4"], "Bolt"),
                         ["Bolt-M3", "Bolt-M4"])
        self.assertEqual(m.filter_prefix(["Bolt", "Nut"], ""), ["Bolt", "Nut"])
        self.assertEqual(m.filter_prefix(["Bolt"], "Screw"), [])

    def test_3_filter_any_prefix(self):
        self.assertEqual(m.filter_any_prefix(["Bolt", "Nut", "Screw"], ["Bo", "Nu"]),
                         ["Bolt", "Nut"])
        self.assertEqual(m.filter_any_prefix(["Bolt"], []), [])

    def test_4_count_by_extension(self):
        self.assertEqual(m.count_by_extension(["a.txt", "b.txt", "c.md", "README"]),
                         {"txt": 2, "md": 1, "": 1})
        self.assertEqual(m.count_by_extension([]), {})

    def test_5_search_records(self):
        recs = {"c": {"name": "Bolt-M4", "qty": 5},
                "b": {"name": "Bolt-M3", "qty": 9},
                "a": {"name": "Nut", "qty": 5}}
        self.assertEqual(m.search_records(recs, "Bolt"), ["b", "c"])
        self.assertEqual(m.search_records(recs, "Screw"), [])
        self.assertEqual(m.search_records(recs, ""), ["b", "a", "c"])
        self.assertEqual(m.search_records({}, "x"), [])

    def test_6_group_by_folder(self):
        self.assertEqual(m.group_by_folder(["/a/x.txt", "/b/y.txt", "/a/z.md"]),
                         {"/a": ["x.txt", "z.md"], "/b": ["y.txt"]})
        self.assertEqual(m.group_by_folder([]), {})


class CacheTTL(unittest.TestCase):
    def setUp(self):
        self.c = Cache()

    def test_7_set_and_get_without_ttl(self):
        self.c.set(1, "a", "x")
        self.assertEqual(self.c.get(2, "a"), "x")
        self.assertEqual(self.c.get(10**9, "a"), "x")
        self.assertIsNone(self.c.get(2, "nope"))

    def test_7_expiry_boundary(self):
        self.c.set(1, "a", "x", ttl=10)     # dies at 11
        self.assertEqual(self.c.get(10, "a"), "x")
        self.assertIsNone(self.c.get(11, "a"))
        self.assertIsNone(self.c.get(12, "a"))

    def test_8_overwriting_replaces_ttl(self):
        self.c.set(1, "a", "x", ttl=10)
        self.c.set(5, "a", "y", ttl=100)    # now dies at 105
        self.assertEqual(self.c.get(50, "a"), "y")
        self.c.set(60, "a", "z")            # ttl None -> no longer expires
        self.assertEqual(self.c.get(10**9, "a"), "z")

    def test_8_reuse_expired_key(self):
        self.c.set(1, "a", "x", ttl=10)
        self.assertIsNone(self.c.get(11, "a"))
        self.c.set(20, "a", "new", ttl=5)
        self.assertEqual(self.c.get(21, "a"), "new")
        self.assertIsNone(self.c.get(25, "a"))

    def test_9_delete(self):
        self.c.set(1, "a", "x")
        self.assertTrue(self.c.delete(2, "a"))
        self.assertIsNone(self.c.get(3, "a"))
        self.assertFalse(self.c.delete(4, "a"))
        self.assertFalse(self.c.delete(4, "nope"))

    def test_9_delete_expired_is_false(self):
        self.c.set(1, "a", "x", ttl=10)
        self.assertFalse(self.c.delete(11, "a"))

    def test_10_keys(self):
        self.c.set(1, "zz", 1)
        self.c.set(1, "ab", 1)
        self.c.set(1, "ac", 1, ttl=10)
        self.assertEqual(self.c.keys(2), ["ab", "ac", "zz"])
        self.assertEqual(self.c.keys(2, "a"), ["ab", "ac"])
        self.assertEqual(self.c.keys(11), ["ab", "zz"])
        self.assertEqual(self.c.keys(11, "a"), ["ab"])
        self.assertEqual(self.c.keys(2, "q"), [])

    def test_10_keys_empty(self):
        self.assertEqual(Cache().keys(1), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
