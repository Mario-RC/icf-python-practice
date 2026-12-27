class SessionStore:
    def __init__(self):
        # key -> list of versions: {"ts":, "value":, "exp":, "deleted":}
        self.hist = {}
        self.pending = None   # None = no transaction open

    # --- helpers ---
    def _version_at(self, key, at):
        """Last version of `key` recorded at or before `at`, or None."""
        best = None
        for v in self.hist.get(key, []):
            if v["ts"] <= at:
                best = v
            else:
                break
        return best

    def _live_value(self, ts, key):
        """(found, value) honouring deletion and expiry at instant ts."""
        v = self._version_at(key, ts)
        if v is None or v["deleted"]:
            return False, None
        if v["exp"] is not None and v["exp"] <= ts:
            return False, None
        return True, v["value"]

    def _record(self, ts, key, value, exp, deleted):
        self.hist.setdefault(key, []).append(
            {"ts": ts, "value": value, "exp": exp, "deleted": deleted})

    def _live_keys(self, ts, prefix):
        out = []
        for key in self.hist:
            if not key.startswith(prefix):
                continue
            found, value = self._live_value(ts, key)
            if found:
                out.append((key, value))
        return sorted(out)

    # --- levels 1 & 2 ---
    def set(self, timestamp, key, value, ttl=None):
        exp = None if ttl is None else timestamp + ttl
        if self.pending is not None:
            self.pending.append((timestamp, key, value, exp, False))
            return
        self._record(timestamp, key, value, exp, False)

    def get(self, timestamp, key):
        found, value = self._live_value(timestamp, key)
        return value if found else None

    def delete(self, timestamp, key):
        found, _ = self._live_value(timestamp, key)
        if not found:
            return False
        if self.pending is not None:
            self.pending.append((timestamp, key, None, None, True))
            return True
        self._record(timestamp, key, None, None, True)
        return True

    # --- level 3 ---
    def get_at(self, timestamp, key, at):
        found, value = self._live_value(at, key)
        return value if found else None

    # --- level 4 ---
    def scan(self, timestamp, prefix):
        return self._live_keys(timestamp, prefix)

    def count(self, timestamp, prefix):
        return len(self._live_keys(timestamp, prefix))

    # --- level 5 ---
    def begin(self, timestamp):
        if self.pending is None:
            self.pending = []

    def commit(self, timestamp):
        if self.pending is None:
            return False
        ops = self.pending
        self.pending = None
        for ts, key, value, exp, deleted in ops:
            self._record(ts, key, value, exp, deleted)
        return True

    def rollback(self, timestamp):
        if self.pending is None:
            return False
        self.pending = None
        return True
