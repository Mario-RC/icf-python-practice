"""
DRILLS 01 — tests. Run:  python dict_set_list_test.py
Tells you which drills pass and which don't. Time each round.
"""

import unittest

import dict_set_list as m


class DictSetList(unittest.TestCase):

    WORDS = ["sun", "moon", "sun", "sea", "sun", "moon"]
    EXPECTED_FREQ = {"sun": 3, "moon": 2, "sea": 1}

    def test_1_freq_get(self):
        self.assertEqual(m.freq_get(self.WORDS), self.EXPECTED_FREQ)
        self.assertEqual(m.freq_get([]), {})

    def test_1_freq_defaultdict(self):
        self.assertEqual(m.freq_defaultdict(self.WORDS), self.EXPECTED_FREQ)

    def test_1_freq_counter(self):
        self.assertEqual(m.freq_counter(self.WORDS), self.EXPECTED_FREQ)

    def test_2_group_setdefault(self):
        pairs = [("fruit", "pear"), ("vegetable", "cabbage"), ("fruit", "plum")]
        self.assertEqual(m.group_setdefault(pairs),
                         {"fruit": ["pear", "plum"], "vegetable": ["cabbage"]})
        self.assertEqual(m.group_setdefault([]), {})

    def test_2_group_defaultdict(self):
        pairs = [("a", 1), ("b", 2), ("a", 3)]
        self.assertEqual(m.group_defaultdict(pairs), {"a": [1, 3], "b": [2]})

    def test_3_invert(self):
        d = {"k1": ["x", "y"], "k2": ["y", "z"], "k3": []}
        self.assertEqual(m.invert(d), {"x": ["k1"], "y": ["k1", "k2"], "z": ["k2"]})
        self.assertEqual(m.invert({}), {})

    def test_4_sum_leaves(self):
        d = {"a": {"x": 1, "y": 2}, "b": {"z": 10}, "c": {}}
        self.assertEqual(m.sum_leaves(d), 13)
        self.assertEqual(m.sum_leaves({}), 0)

    def test_4_prune_empty(self):
        d = {"a": {"x": 1}, "b": {}, "c": {"z": 0}, "d": {}}
        m.prune_empty(d)
        self.assertEqual(d, {"a": {"x": 1}, "c": {"z": 0}})  # mutates in place

    def test_5_dedupe(self):
        self.assertEqual(m.dedupe([3, 1, 3, 2, 1, 4]), [3, 1, 2, 4])
        self.assertEqual(m.dedupe(["b", "a", "b"]), ["b", "a"])
        self.assertEqual(m.dedupe([]), [])

    def test_5_dedupe_oneliner(self):
        self.assertEqual(m.dedupe_oneliner([3, 1, 3, 2, 1, 4]), [3, 1, 2, 4])

    def test_6_three_sets(self):
        a, b, c = {1, 2, 3, 4}, {2, 3, 5}, {3, 4, 6}
        inter, union, diff = m.three_sets(a, b, c)
        self.assertEqual(inter, {3})
        self.assertEqual(union, {1, 2, 3, 4, 5, 6})
        self.assertEqual(diff, {1})          # a - b - c
        self.assertEqual(a, {1, 2, 3, 4})    # don't mutate the inputs

    def test_6_three_dict_keys(self):
        da = {"p": 1, "q": 1, "r": 1}
        db = {"q": 1, "r": 1, "s": 1}
        dc = {"r": 1, "s": 1}
        inter, union, diff = m.three_dict_keys(da, db, dc)
        self.assertEqual(inter, {"r"})
        self.assertEqual(union, {"p", "q", "r", "s"})
        self.assertEqual(diff, {"p"})

    def test_7_safe_pop(self):
        d = {"a": 1}
        self.assertEqual(m.safe_pop(d, "a"), 1)
        self.assertEqual(d, {})
        self.assertIsNone(m.safe_pop(d, "nope"))   # no KeyError

    def test_7_decrement(self):
        counts = {"a": 2, "b": 1}
        self.assertTrue(m.decrement(counts, "a"))
        self.assertEqual(counts, {"a": 1, "b": 1})
        self.assertTrue(m.decrement(counts, "b"))
        self.assertEqual(counts, {"a": 1})         # reached 0 -> deleted
        self.assertFalse(m.decrement(counts, "zz"))
        self.assertEqual(counts, {"a": 1})

    def test_8_flatten(self):
        d = {"o1": {"i1": 1, "i2": 2}, "o2": {"i3": 3}}
        self.assertEqual(m.flatten(d),
                         [("o1", "i1", 1), ("o1", "i2", 2), ("o2", "i3", 3)])
        self.assertEqual(m.flatten({}), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
