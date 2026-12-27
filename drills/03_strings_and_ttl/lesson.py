"""
=================================================================================
LESSON: STRINGS, PREFIXES AND EXPIRY
=================================================================================
Run it:  python lesson.py

Six parts. Parts 4, 5 and 6 are the important ones: expiry shows up at level 3
of almost every ICF, and it's where most tests are lost to an off-by-one
boundary.
=================================================================================
"""

print("""
=================================================================================
PART 1 — splitting text
=================================================================================
    s.split(sep)         splits at EVERY occurrence -> list
    s.rsplit(sep, 1)     splits at the LAST occurrence (the 1 = how many cuts)
    s.partition(sep)     splits at the FIRST -> (before, separator, after)

A detail that bites: split always returns STRINGS. If you're going to compare
as a number, convert it with int().
""")

s = "/folder/sub/file.txt"
print("  s                    :", s)
print("  s.split('/')         :", s.split("/"), "  <- mind the leading ''")
print("  s.rsplit('/', 1)     :", s.rsplit("/", 1), "  <- separates folder and name")
print("  s.rsplit('.', 1)     :", s.rsplit(".", 1), "  <- separates name and extension")
print("  s.partition('/')     :", s.partition("/"))

folder, name = s.rsplit("/", 1)
base, ext = name.rsplit(".", 1)
print("  unpacking            : folder=%r name=%r base=%r ext=%r" % (folder, name, base, ext))


print("""
=================================================================================
PART 2 — prefixes and suffixes
=================================================================================
    s.startswith(p)              True/False
    s.startswith(("a", "b"))     accepts a TUPLE: "does it start with any?"
    s.endswith(".txt")

In the ICF, "search by prefix" is a filter with startswith and nothing more.
With lists of tens or hundreds of elements you do NOT need an index or any
special structure.
""")

names = ["Bolt-M3", "Bolt-M4", "Nut", "Screw"]
print("  names                          :", names)
print("  filter by 'Bolt'               :", [n for n in names if n.startswith("Bolt")])
print("  by 'Bolt' or 'Nut' (tuple)     :", [n for n in names if n.startswith(("Bolt", "Nut"))])
print("  '' is a prefix of everything   :", [n for n in names if n.startswith("")])
print("  prefix = the whole word        :", "Nut".startswith("Nut"))


print("""
=================================================================================
PART 3 — filter and SORT: the level 4 pattern
=================================================================================
This is the pattern behind the `find` exercise. Two separate steps:

    1) FILTER    ->  comprehension with startswith
    2) SORT      ->  sorted with the tie-breaker tuple

The filter looks at a FIELD of the record (rec["name"]), but what you collect
and return are the KEYS (c).
""")

records = {
    "c": {"name": "Bolt-M4", "qty": 5},
    "b": {"name": "Bolt-M3", "qty": 9},
    "a": {"name": "Nut", "qty": 5},
}

print("  records:", records)
print()
cands = [c for c, rec in records.items() if rec["name"].startswith("Bolt")]
print("  1) filter -> candidate keys:", cands)
print("  2) sort   ->", sorted(cands, key=lambda c: (-records[c]["qty"], c)))
print()
print("  in one line:")
print("    ", sorted([c for c, r in records.items() if r['name'].startswith('Bolt')],
                     key=lambda c: (-records[c]["qty"], c)))


print("""
=================================================================================
PART 4 — timestamps: they're just integers
=================================================================================
In the ICF a timestamp is NOT a date. It's an int that grows. You never need
datetime or time: you only add and compare.

    "expires ttl from now"   ->  expires_at = timestamp + ttl
    "still alive at ts?"     ->  compare ts with expires_at

ALWAYS store the absolute expiry instant (expires_at), never the bare ttl. If you
store the ttl, every query would have to know when to start counting from.
""")

print("  add at ts=1 with ttl=10  ->  expires_at =", 1 + 10)
print("  add at ts=1 without ttl  ->  expires_at = None  (never expires)")


print("""
=================================================================================
PART 5 — THE BOUNDARY: <= or <
=================================================================================
This is where tests are lost. The question is: at the EXACT instant of expiry,
is it alive or dead?

If the spec says "at instant timestamp+ttl it is NO LONGER alive", then it is
dead as soon as ts reaches expires_at:

    alive  <=>   ts < expires_at
    dead   <=>   ts >= expires_at        (that is: expires_at <= ts)

Settle this in minute 1 and write it in ONE PLACE ONLY. If the check is repeated
in five methods, changing it later means five edits.
""")


def is_alive(ts, expires_at):
    if expires_at is None:          # None = never expires
        return True
    return ts < expires_at


print("  add at ts=1, ttl=10  ->  expires_at = 11")
for ts in (10, 11, 12):
    print(f"    ts={ts:<3} alive? {is_alive(ts, 11)}")
print("  no expiry            ->", is_alive(10**9, None))


print("""
=================================================================================
PART 6 — the _live helper: the key piece of level 3
=================================================================================
Instead of repeating the check in every method, you centralise it in a helper
that answers two questions at once: does it exist? and is it still alive?

    def _live(self, ts, key):
        rec = self.records.get(key)
        if rec is None:
            return None
        if rec["expires_at"] is not None and rec["expires_at"] <= ts:
            return None
        return rec

From then on, EVERY method starts the same way:

    rec = self._live(ts, key)
    if rec is None:
        return None        # or False, depending on what the test wants

The advantage: an expired record behaves as if it didn't exist, in every method
at once, without touching them one by one. And since nothing gets deleted, there
are no problems with modifying while iterating.
""")


class Store:
    def __init__(self):
        self.records = {}

    def _live(self, ts, key):
        rec = self.records.get(key)
        if rec is None:
            return None
        if rec["expires_at"] is not None and rec["expires_at"] <= ts:
            return None
        return rec

    def add(self, ts, key, name, ttl=None):
        if self._live(ts, key) is not None:      # expired -> the key can be reused
            return False
        self.records[key] = {
            "name": name,
            "expires_at": None if ttl is None else ts + ttl,
        }
        return True

    def get(self, ts, key):
        rec = self._live(ts, key)
        return None if rec is None else rec["name"]

    def live_keys(self, ts):
        return sorted(k for k in self.records if self._live(ts, k) is not None)


st = Store()
st.add(1, "a", "Milk", ttl=10)      # expires at 11
st.add(1, "b", "Bolt")              # never expires

print("  get at ts=10 :", st.get(10, "a"), "/", st.get(10, "b"))
print("  get at ts=11 :", st.get(11, "a"), "/", st.get(11, "b"), " <- 'a' has expired")
print("  live keys at ts=10:", st.live_keys(10))
print("  live keys at ts=11:", st.live_keys(11))
print()
print("  reusing the expired key:")
print("    add at ts=20 :", st.add(20, "a", "Milk2", ttl=5))
print("    get at ts=21 :", st.get(21, "a"))


print("""
=================================================================================
SUMMARY
=================================================================================
    s.split("/")  /  s.rsplit(".", 1)  /  s.partition(":")
    s.startswith(prefix)  /  s.startswith(("a","b"))

    [c for c, r in recs.items() if r["name"].startswith(p)]     filter
    sorted(cands, key=lambda c: (-recs[c]["qty"], c))           sort

    expires_at = None if ttl is None else ts + ttl              store it absolute
    dead  <=>  expires_at is not None and expires_at <= ts      the boundary

    - a _live(ts, key) helper that returns the record or None
    - every method starts by calling it
    - nothing gets deleted: expired = invisible
    - choose <= or < in minute 1, and write it in ONE place

Off you go: strings_ttl.py
=================================================================================
""")
