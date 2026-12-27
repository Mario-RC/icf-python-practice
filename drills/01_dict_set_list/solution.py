"""
DRILLS 01 — REFERENCE SOLUTION. Don't open it until you're done.
"""

from collections import Counter, defaultdict

# =============================================================
# 1. Word frequencies — three versions
# =============================================================
# Key idiom: d.get(k, 0) avoids the KeyError without having to check first.

def freq_get(words):
    d = {}
    for w in words:
        d[w] = d.get(w, 0) + 1
    return d


def freq_defaultdict(words):
    d = defaultdict(int)          # the factory is int, NOT int()
    for w in words:
        d[w] += 1                 # creates the key as 0 and adds
    return dict(d)                # return a plain dict in case the test compares with one


def freq_counter(words):
    return Counter(words)         # Counter is a dict subclass: Counter(x) == {...} works


# =============================================================
# 2. Group (category, name) -> dict[category] = [names]
# =============================================================
# setdefault returns the value (existing or just created), so you can chain
# .append() directly. This is the version that needs no import.

def group_setdefault(pairs):
    d = {}
    for cat, name in pairs:
        d.setdefault(cat, []).append(name)
    return d


def group_defaultdict(pairs):
    d = defaultdict(list)
    for cat, name in pairs:
        d[cat].append(name)
    return dict(d)


# =============================================================
# 3. Invert dict[str, list[str]]  ->  value -> [keys that contain it]
# =============================================================
# Double loop + setdefault. The output keys come in the order the values are met
# while iterating, because dicts preserve insertion order.

def invert(d):
    out = {}
    for key, values in d.items():
        for v in values:
            out.setdefault(v, []).append(key)
    return out


# =============================================================
# 4. Two-level nested dict: add up the leaves and prune the empty ones
# =============================================================
# sum() of a nested generator. And to delete while iterating: list(d.items()).
# Mutating a dict during its own iteration raises RuntimeError.

def sum_leaves(d):
    return sum(v for inner in d.values() for v in inner.values())


def prune_empty(d):
    for key, inner in list(d.items()):   # <-- list() is required
        if not inner:                    # an empty dict is falsy
            del d[key]
    return d                             # it also mutates in place


# =============================================================
# 5. Deduplicate while preserving order of appearance
# =============================================================
# The set is only the "seen", never the output. One-line alternative:
# list(dict.fromkeys(xs))  <-- memorise this one, it comes up a lot.

def dedupe(xs):
    seen = set()
    out = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def dedupe_oneliner(xs):
    return list(dict.fromkeys(xs))


# =============================================================
# 6. Set operations on three sets
# =============================================================
# Operators: &  intersection   |  union   -  difference   ^  symmetric difference
# dict.keys() supports the same operators and returns a set.
# CAREFUL: dict.values() does NOT support them.

def three_sets(a, b, c):
    inter = a & b & c
    union = a | b | c
    diff = a - b - c
    return inter, union, diff


def three_dict_keys(da, db, dc):
    inter = da.keys() & db.keys() & dc.keys()
    union = da.keys() | db.keys() | dc.keys()
    diff = da.keys() - db.keys() - dc.keys()
    return set(inter), set(union), set(diff)


# =============================================================
# 7. Safe pop and decrement-and-delete
# =============================================================
# THESE 5 LINES SHOW UP IN ALMOST EVERY ICF. Make them automatic.

def safe_pop(d, k):
    return d.pop(k, None)         # None if missing, no KeyError


def decrement(counts, k):
    if k not in counts:
        return False
    counts[k] -= 1
    if counts[k] <= 0:
        del counts[k]
    return True


# =============================================================
# 8. Flatten dict[str, dict[str, int]] -> [(outer, inner, value)]
# =============================================================
# In a nested comprehension the `for`s read from left to right, exactly like
# nested loops. The outermost goes first.

def flatten(d):
    return [(outer, inner, v)
            for outer, sub in d.items()
            for inner, v in sub.items()]
