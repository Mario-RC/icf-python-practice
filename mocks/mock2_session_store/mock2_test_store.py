"""
MOCK 2 — Industry Coding Framework (90 min)
===========================================
Implement the `SessionStore` class in `mock2_store.py` (same directory).
Run:  python -m unittest mock2_test_store.py -v

RULES
  - 90 minutes, visible timer. No AI, no Google, no notes.
  - Only https://docs.python.org/3/ allowed.
  - The tests are the source of truth. When the spec is ambiguous, the test wins.
  - Read ALL FIVE LEVELS before writing a single line.

SPEC
----
An in-memory key/value store with expiry, history and transactions.
Every operation takes a `timestamp` (int, non-decreasing in the tests).

LEVEL 1 — basic storage
  set(timestamp, key, value) -> None
      Stores the value under `key`, replacing any previous value.
  get(timestamp, key) -> value | None
      The current value, or None if the key does not exist.
  delete(timestamp, key) -> bool
      True if a live key was removed, False otherwise.

LEVEL 2 — expiry
  set(timestamp, key, value, ttl=None) -> None
      If `ttl` is an int, the key stops being alive at exactly `timestamp + ttl`
      (at that instant it is already gone). If `ttl` is None, it never expires.
      Calling set on an existing key replaces BOTH value and ttl — including
      replacing a ttl with None, which makes it non-expiring again.
      An expired key behaves exactly as if it never existed.

LEVEL 3 — history
  get_at(timestamp, key, at) -> value | None
      The value the key held at instant `at`, honouring the expiry that was in
      force back then, and honouring deletions.
      Every set stores a new version; older versions are not overwritten.
      `at` is always <= timestamp in the tests.
      Returns None if at that instant the key did not exist, had expired,
      or had been deleted.

LEVEL 4 — prefix queries
  scan(timestamp, prefix) -> list[tuple[str, value]]
      Pairs (key, value) of all LIVE keys starting with `prefix`, sorted by
      key ascending. An empty prefix matches every key.
  count(timestamp, prefix) -> int
      How many live keys start with `prefix`.

LEVEL 5 — transactions
  begin(timestamp) -> None
      Opens a transaction. Operations performed inside it are NOT visible to
      scan/count/get until commit. No nesting: begin while a transaction is
      already open simply keeps the current one.
  commit(timestamp) -> bool
      Applies every pending operation. False if no transaction is open.
  rollback(timestamp) -> bool
      Discards every pending operation. False if no transaction is open.

  Inside a transaction, get/scan/count see the state as it was BEFORE begin.
  History (get_at) only records committed operations.
"""

import unittest

from mock2_store import SessionStore


class Level1(unittest.TestCase):
    def setUp(self):
        self.s = SessionStore()

    def test_set_and_get(self):
        self.s.set(1, "a", "x")
        self.assertEqual(self.s.get(2, "a"), "x")

    def test_get_unknown(self):
        self.assertIsNone(self.s.get(1, "nope"))

    def test_set_replaces(self):
        self.s.set(1, "a", "x")
        self.s.set(2, "a", "y")
        self.assertEqual(self.s.get(3, "a"), "y")

    def test_delete(self):
        self.s.set(1, "a", "x")
        self.assertTrue(self.s.delete(2, "a"))
        self.assertIsNone(self.s.get(3, "a"))
        self.assertFalse(self.s.delete(4, "a"))

    def test_delete_unknown(self):
        self.assertFalse(self.s.delete(1, "nope"))


class Level2(unittest.TestCase):
    def setUp(self):
        self.s = SessionStore()

    def test_expiry_boundary(self):
        self.s.set(1, "a", "x", ttl=10)
        self.assertEqual(self.s.get(10, "a"), "x")
        self.assertIsNone(self.s.get(11, "a"))

    def test_no_ttl_never_expires(self):
        self.s.set(1, "a", "x")
        self.assertEqual(self.s.get(10**9, "a"), "x")

    def test_set_replaces_ttl(self):
        self.s.set(1, "a", "x", ttl=10)
        self.s.set(5, "a", "y", ttl=100)
        self.assertEqual(self.s.get(50, "a"), "y")
        self.assertIsNone(self.s.get(106, "a"))

    def test_set_can_clear_ttl(self):
        self.s.set(1, "a", "x", ttl=10)
        self.s.set(5, "a", "y")
        self.assertEqual(self.s.get(10**9, "a"), "y")

    def test_expired_key_can_be_reused(self):
        self.s.set(1, "a", "x", ttl=10)
        self.assertIsNone(self.s.get(11, "a"))
        self.s.set(20, "a", "z", ttl=5)
        self.assertEqual(self.s.get(21, "a"), "z")

    def test_delete_expired_is_false(self):
        self.s.set(1, "a", "x", ttl=10)
        self.assertFalse(self.s.delete(11, "a"))


class Level3(unittest.TestCase):
    def setUp(self):
        self.s = SessionStore()

    def test_get_at_returns_old_version(self):
        self.s.set(1, "a", "v1")
        self.s.set(5, "a", "v2")
        self.assertEqual(self.s.get_at(10, "a", 3), "v1")
        self.assertEqual(self.s.get_at(10, "a", 5), "v2")
        self.assertEqual(self.s.get_at(10, "a", 10), "v2")

    def test_get_at_before_creation(self):
        self.s.set(5, "a", "v1")
        self.assertIsNone(self.s.get_at(10, "a", 4))

    def test_get_at_unknown_key(self):
        self.assertIsNone(self.s.get_at(10, "nope", 5))

    def test_get_at_honours_old_expiry(self):
        self.s.set(1, "a", "v1", ttl=3)      # gone from ts=4
        self.assertEqual(self.s.get_at(100, "a", 3), "v1")
        self.assertIsNone(self.s.get_at(100, "a", 4))

    def test_get_at_honours_deletion(self):
        self.s.set(1, "a", "v1")
        self.s.delete(5, "a")
        self.assertEqual(self.s.get_at(10, "a", 4), "v1")
        self.assertIsNone(self.s.get_at(10, "a", 5))

    def test_get_at_after_reuse(self):
        self.s.set(1, "a", "v1", ttl=3)
        self.s.set(20, "a", "v2")
        self.assertEqual(self.s.get_at(30, "a", 2), "v1")
        self.assertIsNone(self.s.get_at(30, "a", 10))
        self.assertEqual(self.s.get_at(30, "a", 25), "v2")


class Level4(unittest.TestCase):
    def setUp(self):
        self.s = SessionStore()
        self.s.set(1, "user:b", 2)
        self.s.set(1, "user:a", 1)
        self.s.set(1, "cfg:x", 9)

    def test_scan_sorted_by_key(self):
        self.assertEqual(self.s.scan(2, "user:"), [("user:a", 1), ("user:b", 2)])

    def test_scan_empty_prefix(self):
        self.assertEqual(self.s.scan(2, ""),
                         [("cfg:x", 9), ("user:a", 1), ("user:b", 2)])

    def test_scan_no_match(self):
        self.assertEqual(self.s.scan(2, "zzz"), [])

    def test_scan_skips_expired(self):
        self.s.set(2, "user:c", 3, ttl=2)
        self.assertEqual(self.s.scan(3, "user:"),
                         [("user:a", 1), ("user:b", 2), ("user:c", 3)])
        self.assertEqual(self.s.scan(4, "user:"),
                         [("user:a", 1), ("user:b", 2)])

    def test_scan_skips_deleted(self):
        self.s.delete(2, "user:a")
        self.assertEqual(self.s.scan(3, "user:"), [("user:b", 2)])

    def test_count(self):
        self.assertEqual(self.s.count(2, "user:"), 2)
        self.assertEqual(self.s.count(2, ""), 3)
        self.assertEqual(self.s.count(2, "zzz"), 0)


class Level5(unittest.TestCase):
    def setUp(self):
        self.s = SessionStore()

    def test_commit_without_begin(self):
        self.assertFalse(self.s.commit(1))

    def test_rollback_without_begin(self):
        self.assertFalse(self.s.rollback(1))

    def test_writes_invisible_until_commit(self):
        self.s.set(1, "a", "x")
        self.s.begin(2)
        self.s.set(3, "b", "y")
        self.assertIsNone(self.s.get(4, "b"))
        self.assertEqual(self.s.count(4, ""), 1)
        self.assertTrue(self.s.commit(5))
        self.assertEqual(self.s.get(6, "b"), "y")
        self.assertEqual(self.s.count(6, ""), 2)

    def test_rollback_discards(self):
        self.s.set(1, "a", "x")
        self.s.begin(2)
        self.s.set(3, "b", "y")
        self.s.delete(3, "a")
        self.assertTrue(self.s.rollback(4))
        self.assertIsNone(self.s.get(5, "b"))
        self.assertEqual(self.s.get(5, "a"), "x")

    def test_delete_inside_transaction(self):
        self.s.set(1, "a", "x")
        self.s.begin(2)
        self.s.delete(3, "a")
        self.assertEqual(self.s.get(4, "a"), "x")
        self.assertTrue(self.s.commit(5))
        self.assertIsNone(self.s.get(6, "a"))

    def test_second_transaction_after_commit(self):
        self.s.begin(1)
        self.s.set(2, "a", "x")
        self.assertTrue(self.s.commit(3))
        self.assertFalse(self.s.commit(4))
        self.s.begin(5)
        self.s.set(6, "b", "y")
        self.assertTrue(self.s.rollback(7))
        self.assertEqual(self.s.get(8, "a"), "x")
        self.assertIsNone(self.s.get(8, "b"))

    def test_history_only_records_committed(self):
        self.s.begin(1)
        self.s.set(2, "a", "x")
        self.s.rollback(3)
        self.assertIsNone(self.s.get_at(10, "a", 2))
        self.s.begin(4)
        self.s.set(5, "b", "y")
        self.s.commit(6)
        self.assertEqual(self.s.get_at(10, "b", 5), "y")


if __name__ == "__main__":
    unittest.main(verbosity=2)
