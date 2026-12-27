"""
=================================================================================
LESSON: CLASSES, STATE AND COPIES
=================================================================================
Run it:  python lesson_registry.py

Six parts. The summary is at the end, and then you're ready for registry.py
=================================================================================
"""

import copy

print("""
=================================================================================
PART 1 — what a class is and what self is
=================================================================================
A class is a mould. You use the mould to make objects.

    class Box:               <- the mould
        ...

    b = Box()                <- you make ONE object

`self` is the specific object being worked on. Every method receives it as its
first parameter, and Python passes it for you: you write `b.put(5)` and Python
runs `put(b, 5)`.

Inside a class there are two different things that are written the same way:

    self.items      <- ATTRIBUTE. A box where you keep data.
    self.put        <- METHOD. An action you can run.

The classic mistake is calling self.put(x) from inside put, thinking that it
stores something. It stores nothing: it calls itself until Python gives up.
""")


class Box:
    def __init__(self):
        self.items = []          # the attribute is CREATED here, just once

    def put(self, x):
        self.items.append(x)     # append is a method of the LIST

    def count(self):
        return len(self.items)   # another method reads the SAME attribute


b = Box()
b.put("a")
b.put("b")
print("  b.items   :", b.items)
print("  b.count() :", b.count())

b2 = Box()
print("  another box:", b2.items, " <- each object has its own state")


print("""
=================================================================================
PART 2 — __init__ : where everything is decided
=================================================================================
__init__ runs once, when the object is created. That's where you declare the
boxes the state will live in. If an attribute isn't created here, it doesn't exist.

In the ICF, __init__ is the most important decision of the whole exercise: all
five levels do nothing but read and write what you declare there.

RULE FOR CHOOSING THE STRUCTURE:

    operations receive an IDENTIFIER           ->  dict
    (add(key,...), get(key), remove(key))

    each thing has SEVERAL FIELDS              ->  dict of dicts
    (name, quantity, date...)

That covers 90% of ICFs:

    self.records = {}      # key -> {"field1": ..., "field2": ...}
""")


class Registry:
    def __init__(self):
        self.records = {}        # key -> dict of fields

    def add(self, key, name, qty):
        if key in self.records:          # already exists: don't overwrite anything
            return False
        self.records[key] = {"name": name, "qty": qty}
        return True

    def get(self, key):
        return self.records.get(key)     # .get -> None if it doesn't exist


r = Registry()
print("  add('a','Bolt',5) :", r.add("a", "Bolt", 5))
print("  add('a','Nut',99) :", r.add("a", "Nut", 99), " <- already existed")
print("  get('a')          :", r.get("a"))
print("  get('nope')       :", r.get("nope"))
print("  internal state    :", r.records)


print("""
=================================================================================
PART 3 — why dicts and not tuples
=================================================================================
You could store each record as a tuple: ("Bolt", 5). It works at level 1 and
sinks you at level 3.

With a tuple, changing the quantity means rebuilding the whole thing, and adding
a new field means touching EVERY line that unpacks it.
With a dict, you change or add a field in one line and nothing else notices.
""")

as_tuple = ("Bolt", 5)
print("  tuple          :", as_tuple)
print("  changing qty   : it has to be rebuilt ->", (as_tuple[0], 12))

as_dict = {"name": "Bolt", "qty": 5}
as_dict["qty"] = 12                     # one line
as_dict["date"] = 2026                  # new field, nothing breaks
print("  dict           :", as_dict)


print("""
=================================================================================
PART 4 — sorting the state (level 2)
=================================================================================
It's the same as the sorting lesson, applied to self.records.

Iterating over a dict yields KEYS, so sorted(self.records) sorts the keys.
To sort by a field, the lambda receives a key and navigates to the field:

    self.records[c]["qty"]
    ^^^^^^^^^^^^^^^ ^^^^^^^
    the record      the field

And to keep the first k: slice the list at the end, with [:k]
""")

r = Registry()
r.add("c", "Bolt-M4", 5)
r.add("b", "Bolt-M3", 9)
r.add("a", "Nut", 5)

ordered = sorted(r.records, key=lambda c: (-r.records[c]["qty"], c))
print("  keys              :", list(r.records))
print("  sorted            :", ordered, " <- qty desc, key asc")
print("  the first 2       :", ordered[:2])
print("  [:9] with 3 keys  :", ordered[:9], " <- doesn't fail, returns what there is")

print()
print("  filter by NAME prefix and then sort:")
candidates = [c for c, rec in r.records.items() if rec["name"].startswith("Bolt")]
print("    candidates      :", candidates)
print("    sorted          :", sorted(candidates, key=lambda c: (-r.records[c]["qty"], c)))


print("""
=================================================================================
PART 5 — copying: THE PART THAT GOES WRONG (level 3)
=================================================================================
This is level 5 of the mocks.

Remember: a list or a dict doesn't contain objects, it contains REFERENCES to
objects. A shallow copy duplicates the box but not what's inside it: both boxes
end up pointing at the same inner dicts.

    dict(d)  /  d.copy()   -> SHALLOW copy. New box, shared contents.
    copy.deepcopy(d)       -> DEEP copy. Duplicates the contents too.
""")

original = {"a": {"qty": 5}}

shallow = dict(original)
deep = copy.deepcopy(original)

original["a"]["qty"] = 999          # I touch the original's inner dict

print("  original    :", original)
print("  shallow     :", shallow, " <- the 999 leaked into it")
print("  deep        :", deep, " <- intact")
print()
print("  do they share the inner dict?")
print("    shallow    :", shallow["a"] is original["a"])
print("    deep       :", deep["a"] is original["a"])


print("""
=================================================================================
PART 6 — snapshot and restore
=================================================================================
With all of the above, level 3 is just a few lines.

    def snapshot(self):
        self.snap = copy.deepcopy(self.records)
        return len(self.snap)

    def restore(self):
        if self.snap is None:
            return False
        self.records = copy.deepcopy(self.snap)
        return True

TWO DETAILS THAT COST TESTS:

  1) deepcopy when RESTORING too. If you write self.records = self.snap, the
     live state and the snapshot become the SAME object: the next change
     corrupts the copy and you can't restore a second time.

  2) self.snap = None in __init__, to tell "there is no snapshot" apart from
     "there is an empty snapshot". An empty dict {} is false in an if, so
     `if not self.snap` would mix up the two cases. Compare with `is None`.

Import-free alternative, valid only if the nesting is TWO levels deep and the
fields are int/str:

    self.snap = {k: dict(v) for k, v in self.records.items()}
""")

print("  demonstration of detail 1:")


class Broken:
    def __init__(self):
        self.records = {"a": {"qty": 5}}
        self.snap = None

    def snapshot(self):
        self.snap = copy.deepcopy(self.records)

    def restore(self):
        self.records = self.snap          # WRONG: no deepcopy
        return True


m = Broken()
m.snapshot()
m.records["a"]["qty"] = 999
m.restore()
print("    after the 1st restore:", m.records, " <- correct")
m.records["a"]["qty"] = 111
m.restore()
print("    after the 2nd restore:", m.records, " <- BROKEN: the copy got corrupted")

print("""
=================================================================================
SUMMARY
=================================================================================
    class X:
        def __init__(self):
            self.records = {}          # id -> {"field": value}
            self.snap = None

    self.records[key] = {...}                        create
    self.records.get(key)                            read, None if missing
    if key in self.records: ...                      check
    del self.records[key]                            delete
    sorted(self.records, key=lambda c: (-self.records[c]["qty"], c))[:k]
    copy.deepcopy(...)                               a real copy

    - dicts of dicts, never tuples
    - .get() to read without blowing up
    - deepcopy when saving AND when restoring
    - `is None` to tell "there isn't one" from "it's empty"

Off you go: registry.py
=================================================================================
""")
