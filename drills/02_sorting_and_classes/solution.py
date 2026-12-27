"""
DRILLS 02 — REFERENCE SOLUTIONS. Don't open them until you're done.

To check them: copy the relevant part into sorting.py / registry.py
"""

import copy
from collections import Counter

# =============================================================================
# SORTING
# =============================================================================
# The whole section is the same line with different key tuples.


def top_scores(pairs):
    # -x[1] -> score descending ; x[0] -> name ascending
    return [n for n, _ in sorted(pairs, key=lambda x: (-x[1], x[0]))]


def sort_three(rows):
    # only the descending criterion is negated
    return [r[0] for r in sorted(rows, key=lambda r: (-r[1], r[2], r[0]))]


def top_k_words(words, k):
    c = Counter(words)
    # do NOT use c.most_common(k): it breaks ties by insertion, not alphabetically
    ordered = sorted(c, key=lambda w: (-c[w], w))
    return ordered[:k]


def sort_keys_by_value(d):
    # iterating a dict yields its keys; d[k] gets the value
    return sorted(d, key=lambda k: (-d[k], k))


def max_by_value(d):
    # without default=, max() of something empty raises ValueError
    return max(sorted(d), key=lambda k: d[k], default=None)
    # sorted(d) first -> on equal values, max keeps the first one it finds,
    # which is already the alphabetically smallest


def sort_numeric_strings(xs):
    return sorted(xs, key=int)          # key=int, no lambda


def sort_versions(xs):
    # tuple of ints: Python compares element by element on its own
    return sorted(xs, key=lambda s: tuple(int(p) for p in s.split(".")))


class Item:
    def __init__(self, name, qty):
        self.name = name
        self.qty = qty

    def __repr__(self):
        return f"Item({self.name!r}, {self.qty})"


def sort_items(items):
    return [i.name for i in sorted(items, key=lambda i: (-i.qty, i.name))]


# =============================================================================
# REGISTRY
# =============================================================================


class Registry:
    def __init__(self):
        # dict of dicts: the key identifies, the inner dict holds the fields.
        # Adding a field at a later level takes one line.
        self.records = {}
        self.snap = None          # None = "no snapshot yet"

    # ---- level 1 ----
    def add(self, key, name, qty):
        if key in self.records:
            return False
        self.records[key] = {"name": name, "qty": qty}
        return True

    def get(self, key):
        return self.records.get(key)

    def set_qty(self, key, qty):
        if key not in self.records:
            return False
        self.records[key]["qty"] = qty
        return True

    def remove(self, key):
        if key not in self.records:
            return False
        del self.records[key]
        return True

    # ---- level 2 ----
    def top(self, k):
        ordered = sorted(self.records, key=lambda c: (-self.records[c]["qty"], c))
        return ordered[:k]

    def find(self, prefix):
        candidates = [c for c, r in self.records.items()
                      if r["name"].startswith(prefix)]
        return sorted(candidates, key=lambda c: (-self.records[c]["qty"], c))

    # ---- level 3 ----
    def snapshot(self):
        # deepcopy copies the inner dicts too.
        # dict(self.records) or .copy() won't do: they'd share the inner ones.
        self.snap = copy.deepcopy(self.records)
        return len(self.snap)

    def restore(self):
        if self.snap is None:
            return False
        # another deepcopy: if you assigned self.snap directly, the live state
        # and the snapshot would become the same object again and restore()
        # would only work once.
        self.records = copy.deepcopy(self.snap)
        return True

    # Import-free alternative to deepcopy, for two levels of nesting:
    #   self.snap = {k: dict(v) for k, v in self.records.items()}
    # It works because the inner values are int and str (immutable).
    # With three levels of nesting you'd have to go back to deepcopy.
