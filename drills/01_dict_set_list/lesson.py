"""
=================================================================================
LESSON: DICTS, SETS AND LISTS, EXPLAINED FROM SCRATCH
=================================================================================
Run this file:  python lesson.py
It prints what each thing does as it goes. Do run it: seeing the output next to
the code is half of the learning.

It has three parts:
  PART 0 — Which data types Python has and what each one is for.
  PART 1 — The operations of each type that you need to make automatic.
  PART 2 — The 8 drills, commented line by line.

After reading it: repeat the drills starting from a blank file.
=================================================================================
"""

from collections import Counter, defaultdict

# =================================================================================
# PART 0 — PYTHON'S DATA TYPES
# =================================================================================
#
# Python has ~8 types that matter. They fall into two families:
#
#   SCALARS (a single value)
#     int    -> whole number:             42, -7, 0
#     float  -> number with decimals:     3.14, -0.5
#     bool   -> true or false:            True, False
#     str    -> text (string):            "hello"
#     None   -> "absence of a value"      None      (its type is called NoneType)
#
#   CONTAINERS (hold several values)
#     list   -> ordered sequence, can be modified:           [1, 2, 3]
#     tuple  -> ordered sequence, can NOT be modified:       (1, 2, 3)
#     dict   -> key -> value pairs:                          {"a": 1, "b": 2}
#     set    -> no duplicates and no useful order:           {1, 2, 3}
#
# Two properties cut across all of them and explain 90% of the bugs:
#
#   MUTABLE = can be changed after it is created.
#       Mutable:    list, dict, set
#       Immutable:  int, float, bool, str, tuple, None
#     In practice: if you store a list inside a dict and later modify the list,
#     the dict "sees" the change, because they share the same object.
#     That is exactly the level 5 bug (backup/restore) in this kind of exercise.
#
#   HASHABLE = can be used as a dict key or as a set element.
#       Hashable:     int, float, bool, str, tuple, None   (all the immutable ones)
#       NOT hashable: list, dict, set
#     In practice: d[("a", 1)] is legal. d[["a", 1]] raises TypeError.
#     That's why compound keys are built with TUPLES.
#
# In this kind of exercise you will use, most frequent first:
#     dict   (70% of the work: holding the state of the system)
#     list   (returning sorted results)
#     tuple  (compound keys and sort keys)
#     set    ("have I seen this already?")
#     str, int, bool, None (the values and the return values)
# You will hardly ever need float.
#
# ---------------------------------------------------------------------------------
# TRUTHINESS: what counts as false in an `if`
# ---------------------------------------------------------------------------------
#   False:  False, None, 0, 0.0, "", [], (), {}, set()
#   Everything else is true.
# That's why `if not inner:` means "if inner is empty" when inner is a dict.
#
# ---------------------------------------------------------------------------------
# HOW TO PICK THE TYPE IN AN EXERCISE (decision rule)
# ---------------------------------------------------------------------------------
#   "I need to look something up by its identifier"      -> dict
#   "I need to know whether something already exists"    -> set
#   "I need to return things in a specific order"        -> list
#   "I need to combine several fields into one key"      -> tuple
#   "I need a record with several named fields"          -> nested dict
# Never use parallel lists (one list of names and another of quantities).
# A dict of dicts. Always.


print("=" * 70)
print("PART 1 — BASIC OPERATIONS OF EACH TYPE")
print("=" * 70)

# ---------------------------------------------------------------------------------
# LIST — ordered, mutable sequence
# ---------------------------------------------------------------------------------
xs = [10, 20, 30]          # created with square brackets
xs.append(40)              # adds at the end                   -> [10,20,30,40]
xs[0] = 99                 # can be modified by index          -> [99,20,30,40]
first = xs[0]              # index 0 = first element
last = xs[-1]              # index -1 = last element
chunk = xs[1:3]            # slice: from 1 up to 3, NOT including 3
length = len(xs)           # length
exists = 20 in xs          # lookup: True/False (slow, scans the list)
xs.sort()                  # sorts IN PLACE, returns None
sorted_copy = sorted(xs)   # returns a NEW sorted list
print("list:", xs, first, last, chunk, length, exists, sorted_copy)

# TRAP: xs.sort() returns None. `ys = xs.sort()` leaves ys = None.
#       If you want a new list, use sorted().

# ---------------------------------------------------------------------------------
# TUPLE — ordered, IMMUTABLE sequence
# ---------------------------------------------------------------------------------
t = (1, "a", True)         # created with parentheses
# t[0] = 5                 # <-- this would raise TypeError: it can't be modified
a, b, c = t                # unpacking: three variables in one go
single = (5,)              # CAREFUL: a one-element tuple needs the comma
print("tuple:", t, a, b, c, single)

# WHAT IT'S FOR IN AN EXERCISE:
#   1) Compound keys:   stock[("item1", "MAIN")] = 5
#   2) Sort keys:       sorted(xs, key=lambda x: (-x[1], x[0]))
#   3) Returning several values from a function:  return inter, union, diff

# ---------------------------------------------------------------------------------
# DICT — key -> value pairs. The central structure of the whole exercise.
# ---------------------------------------------------------------------------------
d = {"a": 1, "b": 2}       # created with braces and colons
d["c"] = 3                 # add or overwrite
value = d["a"]             # read -> KeyError if "a" doesn't exist
safe = d.get("zz", 0)      # read with a default -> never fails
exists = "a" in d          # checks KEYS (extremely fast)
del d["a"]                 # delete -> KeyError if it doesn't exist
popped = d.pop("zz", None) # delete and return, with a default -> never fails
print("dict:", d, value, safe, exists, popped)

# The three views of a dict:
print("  keys  :", list(d.keys()))     # ["b", "c"]
print("  values:", list(d.values()))   # [2, 3]
print("  pairs :", list(d.items()))    # [("b",2), ("c",3)]

# Iterating over a dict: ALWAYS use .items() if you need both key and value.
for k, v in d.items():
    pass

# Dicts preserve INSERTION ORDER (guaranteed since Python 3.7).
# So you can build output lists by iterating over a dict and they come out in the
# order you inserted the keys. But if the test wants alphabetical order or order
# by value, do NOT rely on insertion order: use sorted().

# BIG TRAP: you can't delete from a dict while iterating over it.
#   for k in d: del d[k]          -> RuntimeError
#   for k in list(d): del d[k]    -> correct (list() takes a snapshot of the keys)

# Nested dict: a dict whose values are dicts. This is how you store a "record".
inventory = {
    "item1": {"name": "Bolt", "qty": 5},       # each item is a dict of fields
    "item2": {"name": "Nut", "qty": 9},
}
inventory["item1"]["qty"] += 1                 # chained access
print("nested dict:", inventory)

# ---------------------------------------------------------------------------------
# SET — collection without duplicates
# ---------------------------------------------------------------------------------
s = {1, 2, 3}              # braces WITHOUT colons
s = set()                  # CAREFUL: {} is an empty DICT, not an empty set
s.add(1); s.add(1)         # adding a duplicate does nothing -> {1}
s.discard(99)              # deletes if present, doesn't fail otherwise
exists = 1 in s            # extremely fast. This is its whole reason to exist.
print("set:", s, exists)

# Set operators (memorise them, there are only four):
A, B = {1, 2, 3}, {2, 3, 4}
print("  A & B (intersection, in both)   :", A & B)      # {2,3}
print("  A | B (union, in either)        :", A | B)      # {1,2,3,4}
print("  A - B (difference, only in A)   :", A - B)      # {1}
print("  A ^ B (symmetric, in just one)  :", A ^ B)      # {1,4}

# ---------------------------------------------------------------------------------
# STR — text. Immutable.
# ---------------------------------------------------------------------------------
s = "/folder/file.txt"
print("str:", s.split("/"))            # split on a separator -> list
print("  rsplit:", s.rsplit(".", 1))   # split from the RIGHT, only once
print("  prefix:", s.startswith("/folder"))   # True/False
print("  prefixes:", s.startswith(("/x", "/folder")))  # accepts a TUPLE
print("  join:", "-".join(["a", "b", "c"]))     # join a list -> "a-b-c"
print("  f-string:", f"item {1} has {5} units") # interpolate variables

# ---------------------------------------------------------------------------------
# WHAT YOU NEED TO KNOW ABOUT FUNCTIONS AND CLASSES
# ---------------------------------------------------------------------------------
def example(required, optional=None):
    # `optional=None` is a parameter with a default value: the caller may leave
    # it out. THIS IS HOW REQUIREMENTS GET ADDED IN LEVELS 3-5 without breaking
    # the calls made by the level 1 tests.
    if optional is None:               # compare against None with `is`, not ==
        return required
    return required + optional


class Example:
    def __init__(self):               # constructor: runs when the object is created
        self.state = {}               # `self` = "this object". State goes here.

    def save(self, k, v):             # every method takes `self` first
        self.state[k] = v             # read and written through self.
        return True

    def load(self, k):
        return self.state.get(k)      # None if it doesn't exist


e = Example()
e.save("x", 1)
print("class:", e.load("x"), e.load("nope"))


print()
print("=" * 70)
print("PART 2 — THE 8 DRILLS, COMMENTED LINE BY LINE")
print("=" * 70)


# =================================================================================
# DRILL 1 — Counting word frequencies. Three versions.
# =================================================================================
# PROBLEM: given ["sun","moon","sun"] return {"sun":2, "moon":1}
# This is the "accumulate in a dict" pattern. It shows up in every level 1.

def freq_get(words):
    d = {}                          # empty dict to accumulate into
    for w in words:                 # go through each word
        # d.get(w, 0) -> the current count of w, or 0 if w isn't there yet.
        # Then +1 and store it. A single line, no `if w in d`.
        d[w] = d.get(w, 0) + 1
    return d


def freq_defaultdict(words):
    # defaultdict(int) is a dict that, when asked for a missing key, CREATES it
    # automatically by calling int() -> which is 0.
    # You pass the FUNCTION int, no parentheses. `defaultdict(int())` is an error.
    d = defaultdict(int)
    for w in words:
        d[w] += 1                   # if w is missing: created as 0, then adds 1
    return dict(d)                  # convert to a plain dict for test comparisons


def freq_counter(words):
    # Counter is a dict specialised in counting. Give it an iterable and you're done.
    # Counter is a SUBCLASS of dict, so Counter(...) == {"sun":2} is True.
    return Counter(words)


print("D1:", freq_get(["sun", "moon", "sun"]),
      freq_defaultdict(["sun", "moon", "sun"]),
      dict(freq_counter(["sun", "moon", "sun"])))


# =================================================================================
# DRILL 2 — Grouping (category, name) pairs into dict[category] = [names]
# =================================================================================
# PROBLEM: [("fruit","pear"), ("fruit","plum")] -> {"fruit": ["pear","plum"]}
# This is the "accumulate into LISTS inside a dict" pattern.

def group_setdefault(pairs):
    d = {}
    for cat, name in pairs:         # unpack the tuple into two variables
        # setdefault(cat, []) does two things:
        #   1) if cat doesn't exist, it creates it with an empty list
        #   2) it RETURNS the list (the new one or the one already there)
        # Because it returns it, I can chain .append() on the same line.
        d.setdefault(cat, []).append(name)
    return d


def group_defaultdict(pairs):
    # defaultdict(list): when asked for a new key, creates it with list() = []
    d = defaultdict(list)
    for cat, name in pairs:
        d[cat].append(name)         # d[cat] always exists -> append directly
    return dict(d)


print("D2:", group_setdefault([("fruit", "pear"), ("vegetable", "cabbage"), ("fruit", "plum")]))


# =================================================================================
# DRILL 3 — Inverting dict[str, list[str]]  ->  value -> [keys that contain it]
# =================================================================================
# PROBLEM: {"k1":["x","y"], "k2":["y"]}  ->  {"x":["k1"], "y":["k1","k2"]}
# This is the "build an inverted index" pattern. It comes up in the search levels.

def invert(d):
    out = {}
    for key, values in d.items():   # outer loop: each key with its list
        for v in values:            # inner loop: each value in that list
            # now the value becomes a key, and the original key goes in the list
            out.setdefault(v, []).append(key)
    return out
    # Note: if d has a key with an empty list, it doesn't show up in the output,
    # because the inner loop never runs.


print("D3:", invert({"k1": ["x", "y"], "k2": ["y", "z"], "k3": []}))


# =================================================================================
# DRILL 4 — Nested dict: adding up all the leaves, and pruning empty dicts
# =================================================================================
# PROBLEM: {"a":{"x":1,"y":2}, "b":{"z":10}} -> adds up to 13
# This is the "walk two levels" pattern plus the "delete while iterating" one.

def sum_leaves(d):
    # Read it from the inside out:
    #   for inner in d.values()   -> each inner dict
    #   for v in inner.values()   -> each value of that inner dict
    #   sum(...)                  -> adds up all the v
    # The order of the `for`s in a comprehension is the same as if they were
    # ordinary nested loops: the outermost first.
    return sum(v for inner in d.values() for v in inner.values())


def sum_leaves_explicit(d):
    # The same thing with ordinary loops. If the comprehension confuses you,
    # write this one. These exercises award no points for elegance.
    total = 0
    for inner in d.values():
        for v in inner.values():
            total += v
    return total


def prune_empty(d):
    # list(d.items()) takes a SNAPSHOT of the pairs before starting.
    # Without that list(), deleting inside the loop raises:
    #   RuntimeError: dictionary changed size during iteration
    for key, inner in list(d.items()):
        if not inner:               # an empty dict is falsy -> this is "if it's empty"
            del d[key]
    return d                        # and it has modified d in place (the original)


example4 = {"a": {"x": 1}, "b": {}, "c": {"z": 0}}
print("D4:", sum_leaves({"a": {"x": 1, "y": 2}, "b": {"z": 10}}),
      prune_empty(example4))


# =================================================================================
# DRILL 5 — Removing duplicates while preserving order of appearance
# =================================================================================
# PROBLEM: [3,1,3,2,1] -> [3,1,2]
# A set() alone is NOT enough, because it loses the order. The set is the "seen".

def dedupe(xs):
    seen = set()                    # what I've already seen (instant lookup)
    out = []                        # the output, built in order
    for x in xs:
        if x not in seen:           # `in` on a set is O(1); on a list, O(n)
            seen.add(x)
            out.append(x)
    return out


def dedupe_oneliner(xs):
    # dict.fromkeys(xs) creates a dict with the elements of xs as its keys.
    # Keys can't repeat and the dict preserves insertion order, so list() of its
    # keys is exactly xs deduplicated in order.
    # MEMORISE THIS ONE. It comes up constantly.
    return list(dict.fromkeys(xs))


print("D5:", dedupe([3, 1, 3, 2, 1, 4]), dedupe_oneliner([3, 1, 3, 2, 1, 4]))


# =================================================================================
# DRILL 6 — Set operations on three sets, and on dict.keys()
# =================================================================================
# PROBLEM: intersection, union and difference of three sets.
# The operators chain from left to right, like additions.

def three_sets(a, b, c):
    inter = a & b & c               # elements that are in ALL THREE
    union = a | b | c               # elements that are in ANY of them
    diff = a - b - c                # in a and in NEITHER of the other two
    return inter, union, diff       # returning three things -> it's a tuple


def three_dict_keys(da, db, dc):
    # d.keys() isn't a list: it's a "view" that SUPPORTS the set operators
    # directly. Very handy for "which keys do they have in common?".
    # CAREFUL: d.values() does NOT support these operators.
    inter = da.keys() & db.keys() & dc.keys()
    union = da.keys() | db.keys() | dc.keys()
    diff = da.keys() - db.keys() - dc.keys()
    # the result is already a set, but I wrap it in set() so the type is
    # unmistakable when the test compares it with {"r"}
    return set(inter), set(union), set(diff)


print("D6:", three_sets({1, 2, 3, 4}, {2, 3, 5}, {3, 4, 6}))


# =================================================================================
# DRILL 7 — Safe deletion and "decrement, and delete when it reaches zero"
# =================================================================================
# THESE TWO FUNCTIONS ARE THE MOST COMMON PATTERN IN THESE EXERCISES.
# They appear in every "remove stock", "cancel booking" or "delete key" operation.

def safe_pop(d, k):
    # pop with a second argument never raises KeyError: it returns the default.
    # Without the second argument, d.pop("nope") raises KeyError.
    return d.pop(k, None)


def decrement(counts, k):
    if k not in counts:             # the key doesn't exist -> nothing to do
        return False
    counts[k] -= 1                  # decrement
    if counts[k] <= 0:              # <= rather than ==, to guard against negatives
        del counts[k]               # the counter hit zero: the key disappears
    return True


c7 = {"a": 2, "b": 1}
decrement(c7, "a"); decrement(c7, "b")
print("D7:", safe_pop({"a": 1}, "nope"), c7)   # "b" is gone


# =================================================================================
# DRILL 8 — Flattening dict[str, dict[str, int]] into a list of tuples
# =================================================================================
# PROBLEM: {"o1":{"i1":1}} -> [("o1","i1",1)]
# This is the step before sorting: level 4 asks for "the k largest", and to sort
# you first need a LIST of tuples.

def flatten(d):
    return [(outer, inner, v)                 # what I build on each pass
            for outer, sub in d.items()       # outer loop (first)
            for inner, v in sub.items()]      # inner loop (second)


def flatten_explicit(d):
    out = []
    for outer, sub in d.items():
        for inner, v in sub.items():
            out.append((outer, inner, v))     # CAREFUL: double parentheses.
            # append() takes ONE argument, and that argument is the tuple.
    return out


print("D8:", flatten({"o1": {"i1": 1, "i2": 2}, "o2": {"i3": 3}}))

print()
print("Now close this file and write the 15 functions in dict_set_list.py")
