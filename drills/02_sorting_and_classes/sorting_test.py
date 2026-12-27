"""DRILLS 02, sorting — tests. Run:  python sorting_test.py"""

import unittest

import sorting as m
from sorting import Item


class Sorting(unittest.TestCase):

    def test_1_top_scores(self):
        self.assertEqual(m.top_scores([("ann", 5), ("luke", 9), ("beth", 5)]),
                         ["luke", "ann", "beth"])
        self.assertEqual(m.top_scores([]), [])
        self.assertEqual(m.top_scores([("z", 1), ("a", 1)]), ["a", "z"])

    def test_2_sort_three(self):
        rows = [("ann", 5, 30), ("luke", 5, 10), ("beth", 9, 99), ("zoe", 5, 10)]
        self.assertEqual(m.sort_three(rows), ["beth", "luke", "zoe", "ann"])
        self.assertEqual(m.sort_three([]), [])

    def test_3_top_k_words(self):
        words = ["sun", "sea", "sun", "moon", "sea", "zoo"]
        self.assertEqual(m.top_k_words(words, 2), ["sea", "sun"])
        self.assertEqual(m.top_k_words(words, 3), ["sea", "sun", "moon"])
        self.assertEqual(m.top_k_words(["b", "a"], 5), ["a", "b"])
        self.assertEqual(m.top_k_words(words, 0), [])

    def test_4_sort_keys_by_value(self):
        self.assertEqual(m.sort_keys_by_value({"ann": 5, "luke": 9, "beth": 5}),
                         ["luke", "ann", "beth"])
        self.assertEqual(m.sort_keys_by_value({}), [])

    def test_5_max_by_value(self):
        self.assertEqual(m.max_by_value({"ann": 5, "luke": 9}), "luke")
        self.assertEqual(m.max_by_value({"beth": 5, "ann": 5}), "ann")
        self.assertIsNone(m.max_by_value({}))

    def test_6_sort_numeric_strings(self):
        self.assertEqual(m.sort_numeric_strings(["10", "9", "2", "33"]),
                         ["2", "9", "10", "33"])
        self.assertEqual(m.sort_numeric_strings([]), [])

    def test_7_sort_versions(self):
        self.assertEqual(m.sort_versions(["1.2.10", "1.10.2", "1.2.3"]),
                         ["1.2.3", "1.2.10", "1.10.2"])
        self.assertEqual(m.sort_versions(["2.0.0", "1.99.99"]),
                         ["1.99.99", "2.0.0"])

    def test_8_sort_items(self):
        items = [Item("ann", 5), Item("luke", 9), Item("beth", 5)]
        self.assertEqual(m.sort_items(items), ["luke", "ann", "beth"])
        self.assertEqual(m.sort_items([]), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
