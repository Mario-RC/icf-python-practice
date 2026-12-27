"""DRILLS 03 — REFERENCE SOLUTION. Don't open it until you're done."""

def split_path(path):
    folder, name = path.rsplit("/", 1)
    base, ext = name.rsplit(".", 1)
    return (folder, base, ext)

def filter_prefix(names, prefix):
    return [n for n in names if n.startswith(prefix)]

def filter_any_prefix(names, prefixes):
    return [n for n in names if n.startswith(tuple(prefixes))]

def count_by_extension(paths):
    d = {}
    for p in paths:
        ext = p.rsplit(".", 1)[1] if "." in p else ""
        d[ext] = d.get(ext, 0) + 1
    return d

def search_records(records, prefix):
    c = [k for k, r in records.items() if r["name"].startswith(prefix)]
    return sorted(c, key=lambda k: (-records[k]["qty"], k))

def group_by_folder(paths):
    d = {}
    for p in paths:
        folder, name = p.rsplit("/", 1)
        d.setdefault(folder, []).append(name)
    return d

class Cache:
    def __init__(self):
        self.data = {}

    def _live(self, ts, key):
        rec = self.data.get(key)
        if rec is None:
            return None
        if rec["exp"] is not None and rec["exp"] <= ts:
            return None
        return rec

    def set(self, timestamp, key, value, ttl=None):
        self.data[key] = {"value": value,
                          "exp": None if ttl is None else timestamp + ttl}

    def get(self, timestamp, key):
        rec = self._live(timestamp, key)
        return None if rec is None else rec["value"]

    def delete(self, timestamp, key):
        if self._live(timestamp, key) is None:
            return False
        del self.data[key]
        return True

    def keys(self, timestamp, prefix=""):
        return sorted(k for k in self.data
                      if self._live(timestamp, k) is not None and k.startswith(prefix))
