"""
MOCK 4 — Support Ticket System (90 min)
=======================================
Implement the `TicketSystem` class in `mock4_tickets.py` (same directory).
Run:  python -m unittest mock4_test_tickets.py -v

This one is deliberately typical: the data structure you pick at level 1 works
all the way to level 5. Every level adds a FIELD or a METHOD, never a rewrite
— as long as you store each ticket as a dict of named fields.

RULES
  - 90 minutes, visible timer. No AI, no Google, no notes.
  - Only https://docs.python.org/3/ allowed.
  - The tests are the source of truth.
  - Read ALL FIVE LEVELS before writing a single line.

SPEC
----
A support ticket tracker. Every operation takes a `timestamp` (int,
non-decreasing in the tests).

LEVEL 1 — create and read
  create(timestamp, ticket_id, title, reporter) -> bool
      Creates the ticket with status "open".
      True if created; False if that id already exists.
  get(timestamp, ticket_id) -> dict | None
      A dict with exactly these keys: "title", "reporter", "status".
      None if the ticket does not exist.
  close(timestamp, ticket_id) -> bool
      Sets the status to "closed".
      True if it was open; False if the ticket does not exist or was already
      closed.

LEVEL 2 — assignment
  assign(timestamp, ticket_id, agent) -> bool
      Assigns the ticket to `agent`, replacing any previous assignee.
      False if the ticket does not exist or is closed.
  get() now returns a fourth key, "assignee": the agent's name, or None if
      nobody is assigned.
  unassigned(timestamp) -> list[str]
      Ids of the OPEN tickets with no assignee, sorted by id ascending.

LEVEL 3 — priority
  set_priority(timestamp, ticket_id, priority) -> bool
      `priority` is an int; higher means more urgent. Default for new
      tickets is 0. False if the ticket does not exist or is closed.
  get() now returns a fifth key, "priority".
  top_open(timestamp, k) -> list[str]
      Ids of the k OPEN tickets with the highest priority, sorted by priority
      descending and, on ties, by id ascending. Fewer than k open tickets
      means all of them.

LEVEL 4 — agent workload
  agent_load(timestamp, agent) -> int
      How many OPEN tickets are currently assigned to `agent`.
  top_agents(timestamp, k) -> list[str]
      The k agents with the most open tickets, sorted by count descending
      and, on ties, by agent name ascending. Agents with zero open tickets
      are not listed at all.
  reassign_all(timestamp, from_agent, to_agent) -> int
      Moves every OPEN ticket assigned to `from_agent` over to `to_agent`.
      Returns how many were moved.

LEVEL 5 — history
  Every state change (create, close, assign, set_priority, reassign_all)
  is recorded with its timestamp.

  history(timestamp, ticket_id) -> list[tuple[int, str]]
      Pairs (timestamp, action) for the ticket, oldest first. The action
      strings are exactly: "created", "closed", "assigned", "priority".
      A reassign_all records "assigned" on each ticket it moves.
      Empty list if the ticket does not exist.
      Only successful operations are recorded.
  status_at(timestamp, ticket_id, at) -> str | None
      The status ("open" or "closed") the ticket had at instant `at`.
      None if it did not exist yet at that instant.
"""

import unittest

from mock4_tickets import TicketSystem


class Level1(unittest.TestCase):
    def setUp(self):
        self.t = TicketSystem()

    def test_create_and_get(self):
        self.assertTrue(self.t.create(1, "T1", "Login broken", "ann"))
        got = self.t.get(2, "T1")
        self.assertEqual(got["title"], "Login broken")
        self.assertEqual(got["reporter"], "ann")
        self.assertEqual(got["status"], "open")

    def test_create_duplicate(self):
        self.t.create(1, "T1", "A", "ann")
        self.assertFalse(self.t.create(2, "T1", "B", "beth"))
        self.assertEqual(self.t.get(3, "T1")["title"], "A")

    def test_get_unknown(self):
        self.assertIsNone(self.t.get(1, "nope"))

    def test_close(self):
        self.t.create(1, "T1", "A", "ann")
        self.assertTrue(self.t.close(2, "T1"))
        self.assertEqual(self.t.get(3, "T1")["status"], "closed")
        self.assertFalse(self.t.close(4, "T1"))
        self.assertFalse(self.t.close(4, "nope"))

    def test_create_duplicate_of_closed(self):
        self.t.create(1, "T1", "A", "ann")
        self.t.close(2, "T1")
        self.assertFalse(self.t.create(3, "T1", "B", "beth"))
        got = self.t.get(4, "T1")
        self.assertEqual(got["title"], "A")
        self.assertEqual(got["status"], "closed")


class Level2(unittest.TestCase):
    def setUp(self):
        self.t = TicketSystem()
        self.t.create(1, "T1", "A", "ann")

    def test_assign(self):
        self.assertIsNone(self.t.get(2, "T1")["assignee"])
        self.assertTrue(self.t.assign(3, "T1", "bob"))
        self.assertEqual(self.t.get(4, "T1")["assignee"], "bob")

    def test_assign_replaces(self):
        self.t.assign(3, "T1", "bob")
        self.t.assign(4, "T1", "carl")
        self.assertEqual(self.t.get(5, "T1")["assignee"], "carl")

    def test_assign_invalid(self):
        self.assertFalse(self.t.assign(3, "nope", "bob"))
        self.t.close(4, "T1")
        self.assertFalse(self.t.assign(5, "T1", "bob"))

    def test_unassigned(self):
        self.t.create(2, "T3", "C", "ann")
        self.t.create(2, "T2", "B", "ann")
        self.t.assign(3, "T2", "bob")
        self.assertEqual(self.t.unassigned(4), ["T1", "T3"])
        self.t.close(5, "T1")
        self.assertEqual(self.t.unassigned(6), ["T3"])

    def test_unassigned_empty(self):
        self.assertEqual(TicketSystem().unassigned(1), [])


class Level3(unittest.TestCase):
    def setUp(self):
        self.t = TicketSystem()
        self.t.create(1, "T1", "A", "ann")
        self.t.create(1, "T2", "B", "ann")
        self.t.create(1, "T3", "C", "ann")

    def test_default_priority_is_zero(self):
        self.assertEqual(self.t.get(2, "T1")["priority"], 0)

    def test_set_priority(self):
        self.assertTrue(self.t.set_priority(2, "T1", 5))
        self.assertEqual(self.t.get(3, "T1")["priority"], 5)
        self.assertFalse(self.t.set_priority(2, "nope", 5))

    def test_set_priority_on_closed(self):
        self.t.close(2, "T1")
        self.assertFalse(self.t.set_priority(3, "T1", 5))

    def test_top_open_order_and_ties(self):
        self.t.set_priority(2, "T2", 9)
        self.t.set_priority(2, "T3", 5)
        self.t.set_priority(2, "T1", 5)
        self.assertEqual(self.t.top_open(3, 2), ["T2", "T1"])
        self.assertEqual(self.t.top_open(3, 9), ["T2", "T1", "T3"])
        self.assertEqual(self.t.top_open(3, 0), [])

    def test_top_open_skips_closed(self):
        self.t.set_priority(2, "T2", 9)
        self.t.close(3, "T2")
        self.assertEqual(self.t.top_open(4, 1), ["T1"])


class Level4(unittest.TestCase):
    def setUp(self):
        self.t = TicketSystem()
        for i in (1, 2, 3, 4):
            self.t.create(1, "T%d" % i, "x", "ann")
        self.t.assign(2, "T1", "bob")
        self.t.assign(2, "T2", "bob")
        self.t.assign(2, "T3", "alice")

    def test_agent_load(self):
        self.assertEqual(self.t.agent_load(3, "bob"), 2)
        self.assertEqual(self.t.agent_load(3, "alice"), 1)
        self.assertEqual(self.t.agent_load(3, "nobody"), 0)

    def test_agent_load_ignores_closed(self):
        self.t.close(3, "T1")
        self.assertEqual(self.t.agent_load(4, "bob"), 1)

    def test_top_agents(self):
        self.assertEqual(self.t.top_agents(3, 2), ["bob", "alice"])
        self.assertEqual(self.t.top_agents(3, 9), ["bob", "alice"])

    def test_top_agents_tie_by_name(self):
        self.t.assign(3, "T4", "alice")
        self.assertEqual(self.t.top_agents(4, 2), ["alice", "bob"])

    def test_top_agents_empty(self):
        self.assertEqual(TicketSystem().top_agents(1, 3), [])

    def test_reassign_all(self):
        self.assertEqual(self.t.reassign_all(3, "bob", "alice"), 2)
        self.assertEqual(self.t.agent_load(4, "bob"), 0)
        self.assertEqual(self.t.agent_load(4, "alice"), 3)
        self.assertEqual(self.t.reassign_all(5, "nobody", "alice"), 0)

    def test_reassign_all_skips_closed(self):
        self.t.close(3, "T1")
        self.assertEqual(self.t.reassign_all(4, "bob", "alice"), 1)


class Level5(unittest.TestCase):
    def setUp(self):
        self.t = TicketSystem()

    def test_history_records_actions(self):
        self.t.create(1, "T1", "A", "ann")
        self.t.assign(5, "T1", "bob")
        self.t.set_priority(7, "T1", 3)
        self.t.close(9, "T1")
        self.assertEqual(self.t.history(10, "T1"),
                         [(1, "created"), (5, "assigned"),
                          (7, "priority"), (9, "closed")])

    def test_history_unknown_ticket(self):
        self.assertEqual(self.t.history(1, "nope"), [])

    def test_history_ignores_failed_operations(self):
        self.t.create(1, "T1", "A", "ann")
        self.t.close(5, "T1")
        self.t.close(6, "T1")                 # already closed -> not recorded
        self.t.assign(7, "T1", "bob")         # closed -> not recorded
        self.assertEqual(self.t.history(10, "T1"), [(1, "created"), (5, "closed")])

    def test_history_records_reassign(self):
        self.t.create(1, "T1", "A", "ann")
        self.t.assign(2, "T1", "bob")
        self.t.reassign_all(6, "bob", "alice")
        self.assertEqual(self.t.history(10, "T1"),
                         [(1, "created"), (2, "assigned"), (6, "assigned")])

    def test_status_at(self):
        self.t.create(1, "T1", "A", "ann")
        self.t.close(5, "T1")
        self.assertIsNone(self.t.status_at(10, "T1", 0))
        self.assertEqual(self.t.status_at(10, "T1", 1), "open")
        self.assertEqual(self.t.status_at(10, "T1", 4), "open")
        self.assertEqual(self.t.status_at(10, "T1", 5), "closed")
        self.assertEqual(self.t.status_at(10, "T1", 9), "closed")

    def test_status_at_unknown(self):
        self.assertIsNone(self.t.status_at(10, "nope", 5))


if __name__ == "__main__":
    unittest.main(verbosity=2)
