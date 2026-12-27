# MOCK 4 — Support Ticket System. Timer: 90:00.
# Read all 5 levels in mock4_test_tickets.py first (6 min max).
# Run:  python -m unittest mock4_test_tickets.py -v


class TicketSystem:
    def __init__(self):
        # TODO: implement this method
        self.ticket = {}

    def _open(self, timestamp, ticket_id):
        ti = self.ticket.get(ticket_id)
        if ti is None or ti["status"] != "open":
            return None
        # if ti["exp"] is not None and ti["exp"] <= timestamp:
        #     return None
        return ti

    # ------------------------------------------------------------------
    # LEVEL 1
    # ------------------------------------------------------------------

    def create(self, timestamp, ticket_id, title, reporter):
        """
        Creates the ticket with status "open".
        True if created; False if that id already exists.
        """
        # TODO: implement this method
        ti = self._open(timestamp, ticket_id)
        if ti is not None:
            return False
        self.ticket[ticket_id] = {
            "title": title,
            "reporter": reporter,
            "status": "open",
            "assignee": None,
            "priority": 0,
            "log": [(timestamp, "created")]
        }
        return True

    def get(self, timestamp, ticket_id):
        """
        A dict with the ticket fields, or None if it does not exist.
        Level 1 keys: "title", "reporter", "status".
        Level 2 adds "assignee". Level 3 adds "priority".
        """
        # TODO: implement this method
        ti = self.ticket.get(ticket_id)
        if ti is None:
            return None
        return {
            "title": ti["title"],
            "reporter": ti["reporter"],
            "status": ti["status"],
            "assignee": ti["assignee"],
            "priority": 0,
            "log": ti["log"]
        }

    def close(self, timestamp, ticket_id):
        """
        Sets the status to "closed".
        True if it was open; False if unknown or already closed.
        """
        # TODO: implement this method
        ti = self._open(timestamp, ticket_id)
        if ti is None:
            return False
        ti["status"] = "closed"
        ti["log"].append((timestamp, "closed"))
        return True

    # ------------------------------------------------------------------
    # LEVEL 2
    # ------------------------------------------------------------------

    def assign(self, timestamp, ticket_id, agent):
        """
        Assigns the ticket to `agent`, replacing any previous assignee.
        False if the ticket does not exist or is closed.
        """
        # TODO: implement this method
        ti = self._open(timestamp, ticket_id)
        if ti is None:
            return False
        ti["assignee"] = agent
        ti["log"].append((timestamp, "assigned"))
        return True

    def unassigned(self, timestamp):
        """
        Ids of the OPEN tickets with no assignee, sorted by id ascending.
        """
        # TODO: implement this method
        open_tickets = []
        for ticket_id in self.ticket:
            ti = self._open(timestamp, ticket_id)
            if ti is not None:
                if ti["assignee"] is None:
                    open_tickets.append(ticket_id)
        return sorted(open_tickets)

    # ------------------------------------------------------------------
    # LEVEL 3
    # ------------------------------------------------------------------

    def set_priority(self, timestamp, ticket_id, priority):
        """
        Sets the priority (int, higher = more urgent). Default is 0.
        False if the ticket does not exist or is closed.
        """
        # TODO: implement this method
        ti = self._open(timestamp, ticket_id)
        if ti is None:
            return False
        ti["priority"] = priority
        ti["log"].append((timestamp, "priority"))
        return True

    def top_open(self, timestamp, k):
        """
        Ids of the k OPEN tickets with the highest priority, sorted by
        priority descending and, on ties, by id ascending.
        """
        # TODO: implement this method
        ticket_p = []
        for ti_id in self.ticket:
            ti = self._open(timestamp, ti_id)
            if ti is not None:
                ticket_p.append(ti_id)
        return sorted(ticket_p, key=lambda t_id: (-self.ticket[t_id]["priority"], t_id))[:k]

    # ------------------------------------------------------------------
    # LEVEL 4
    # ------------------------------------------------------------------

    def agent_load(self, timestamp, agent):
        """
        How many OPEN tickets are currently assigned to `agent`.
        """
        # TODO: implement this method
        ticket_a = []
        for ti_id in self.ticket:
            ti = self._open(timestamp, ti_id)
            if ti is not None:
                if ti["assignee"] == agent:
                    ticket_a.append(ti_id)
        return len(ticket_a)

    def top_agents(self, timestamp, k):
        """
        The k agents with the most open tickets, sorted by count descending
        and, on ties, by agent name ascending. Agents with zero open tickets
        are not listed.
        """
        # TODO: implement this method
        counts = {}
        for ti_id in self.ticket:
            ti = self._open(timestamp, ti_id)
            if ti is not None:
                if ti["assignee"] is not None:
                    counts[ti["assignee"]] = counts.get(ti["assignee"], 0) + 1
        return sorted(counts, key=lambda name: (-counts[name], name))[:k]

    def reassign_all(self, timestamp, from_agent, to_agent):
        """
        Moves every OPEN ticket assigned to `from_agent` over to `to_agent`.
        Returns how many were moved.
        """
        # TODO: implement this method
        counts = 0
        for ti_id in self.ticket:
            ti = self._open(timestamp, ti_id)
            if ti is not None:
                if ti["assignee"] == from_agent:
                    ti["assignee"] = to_agent
                    ti["log"].append((timestamp, "assigned"))
                    counts += 1
        return counts

    # ------------------------------------------------------------------
    # LEVEL 5
    # ------------------------------------------------------------------

    def history(self, timestamp, ticket_id):
        """
        Pairs (timestamp, action) for the ticket, oldest first.
        Actions: "created", "closed", "assigned", "priority".
        Only successful operations are recorded.
        Empty list if the ticket does not exist.
        """
        # TODO: implement this method
        ti = self.ticket.get(ticket_id)
        return [] if ti is None else self.ticket[ticket_id]["log"]
        

    def status_at(self, timestamp, ticket_id, at):
        """
        The status ("open" or "closed") the ticket had at instant `at`.
        None if it did not exist yet at that instant.
        """
        # TODO: implement this method
        ti = self.ticket.get(ticket_id)
        if ti is None:
            return None
        status = None
        for ts, st in ti["log"]:        
            if ts == at:
                if st == "created":
                    status = "open"
                if st == "closed":
                    status = "closed"
        return status
