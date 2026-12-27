class TicketSystem:
    def __init__(self):
        # ticket_id -> {"title","reporter","status","assignee","priority","log"}
        self.tickets = {}

    def _open(self, ticket_id):
        t = self.tickets.get(ticket_id)
        if t is None or t["status"] != "open":
            return None
        return t

    # --- level 1 ---
    def create(self, timestamp, ticket_id, title, reporter):
        if ticket_id in self.tickets:
            return False
        self.tickets[ticket_id] = {
            "title": title,
            "reporter": reporter,
            "status": "open",
            "assignee": None,
            "priority": 0,
            "log": [(timestamp, "created")],
        }
        return True

    def get(self, timestamp, ticket_id):
        t = self.tickets.get(ticket_id)
        if t is None:
            return None
        return {k: t[k] for k in ("title", "reporter", "status",
                                  "assignee", "priority")}

    def close(self, timestamp, ticket_id):
        t = self._open(ticket_id)
        if t is None:
            return False
        t["status"] = "closed"
        t["log"].append((timestamp, "closed"))
        return True

    # --- level 2 ---
    def assign(self, timestamp, ticket_id, agent):
        t = self._open(ticket_id)
        if t is None:
            return False
        t["assignee"] = agent
        t["log"].append((timestamp, "assigned"))
        return True

    def unassigned(self, timestamp):
        return sorted(i for i, t in self.tickets.items()
                      if t["status"] == "open" and t["assignee"] is None)

    # --- level 3 ---
    def set_priority(self, timestamp, ticket_id, priority):
        t = self._open(ticket_id)
        if t is None:
            return False
        t["priority"] = priority
        t["log"].append((timestamp, "priority"))
        return True

    def top_open(self, timestamp, k):
        ids = [i for i, t in self.tickets.items() if t["status"] == "open"]
        ids.sort(key=lambda i: (-self.tickets[i]["priority"], i))
        return ids[:k]

    # --- level 4 ---
    def agent_load(self, timestamp, agent):
        return sum(1 for t in self.tickets.values()
                   if t["status"] == "open" and t["assignee"] == agent)

    def top_agents(self, timestamp, k):
        counts = {}
        for t in self.tickets.values():
            if t["status"] == "open" and t["assignee"] is not None:
                counts[t["assignee"]] = counts.get(t["assignee"], 0) + 1
        agents = sorted(counts, key=lambda a: (-counts[a], a))
        return agents[:k]

    def reassign_all(self, timestamp, from_agent, to_agent):
        moved = 0
        for t in self.tickets.values():
            if t["status"] == "open" and t["assignee"] == from_agent:
                t["assignee"] = to_agent
                t["log"].append((timestamp, "assigned"))
                moved += 1
        return moved

    # --- level 5 ---
    def history(self, timestamp, ticket_id):
        t = self.tickets.get(ticket_id)
        return [] if t is None else list(t["log"])

    def status_at(self, timestamp, ticket_id, at):
        t = self.tickets.get(ticket_id)
        if t is None:
            return None
        status = None
        for ts, action in t["log"]:
            if ts > at:
                break
            if action == "created":
                status = "open"
            elif action == "closed":
                status = "closed"
        return status
