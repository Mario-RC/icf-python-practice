"""
=================================================================================
LESSON: HIERARCHIES, DATA FORMATS, STACKS AND QUEUES
=================================================================================
Run it:  python lesson.py

These are the three topics from the official ICF document still left to cover:
  - PARTS 1 to 4: hierarchies (paths, per-folder totals, capacity)
  - PARTS 5 and 6: data formats (CSV in a string, lists of dicts)
  - PARTS 7 and 8: stacks and queues
=================================================================================
"""

from collections import deque

print("""
=================================================================================
PART 1 — hierarchies: do NOT build a tree
=================================================================================
When an ICF mentions nested folders, it's tempting to build a tree of nodes with
children. DON'T: it's a lot of code and slow to write.

The full path already contains the whole hierarchy. Keep a FLAT dict
    full path -> record
and derive the hierarchy by splitting the string whenever you need it.

    "/docs/2026/report.pdf"
     ^^^^^^^^^^ the hierarchy is right here, no need to duplicate it
""")

files = {
    "/docs/report.pdf": {"size": 100},
    "/docs/2026/january.txt": {"size": 50},
    "/docs/2026/february.txt": {"size": 70},
    "/photos/a.jpg": {"size": 300},
}
print("  flat structure:")
for k, v in files.items():
    print("   ", k, "->", v)


print("""
=================================================================================
PART 2 — breaking down a path
=================================================================================
    p.rsplit("/", 1)   -> (folder, name)     the last slash
    p.split("/")       -> all the segments   (the first one comes out empty)

And to know whether something is INSIDE a folder, startswith with a trailing
slash. The trailing slash matters: without it, "/doc" would also match "/docs".
""")

p = "/docs/2026/january.txt"
print("  path                :", p)
print("  rsplit('/', 1)      :", p.rsplit("/", 1))
print("  split('/')          :", p.split("/"))
print("  useful segments     :", [s for s in p.split("/") if s])
print()
print("  is it inside /docs?")
print("    startswith('/docs/')  :", p.startswith("/docs/"))
print("  the trailing slash matters:")
print("    '/docs2/x'.startswith('/docs')  :", "/docs2/x".startswith("/docs"), " <- false positive")
print("    '/docs2/x'.startswith('/docs/') :", "/docs2/x".startswith("/docs/"))


print("""
=================================================================================
PART 3 — the ancestor folders of a path
=================================================================================
To accumulate sizes "per folder and all of its parents" you need the list of
ancestors of a path. You build it by accumulating segments.
""")


def ancestors(path):
    """Every folder that contains `path`, from the outermost to the innermost."""
    parts = [s for s in path.split("/") if s]
    out = []
    acc = ""
    for seg in parts[:-1]:          # the last segment is the file, not a folder
        acc = acc + "/" + seg
        out.append(acc)
    return out


for path in ("/docs/2026/january.txt", "/photos/a.jpg", "/root.txt"):
    print("  %-24s -> %s" % (path, ancestors(path)))


print("""
=================================================================================
PART 4 — per-folder totals and capacity limits
=================================================================================
Two operations that come up a lot:

  A) "total size of a folder, including subfolders"
     -> iterate and add up whatever starts with the folder + "/"

  B) "reject the upload if it exceeds the capacity"
     -> compute the total BEFORE writing, and reject without touching anything
""")


def folder_size(files, folder):
    prefix = folder if folder.endswith("/") else folder + "/"
    return sum(v["size"] for k, v in files.items() if k.startswith(prefix))


print("  size of /docs        :", folder_size(files, "/docs"))
print("  size of /docs/2026   :", folder_size(files, "/docs/2026"))
print("  size of /photos      :", folder_size(files, "/photos"))
print()
print("  capacity: check BEFORE writing")
capacity = 600
total = sum(v["size"] for v in files.values())
print("    used                :", total, "of", capacity)
for new in (100, 300):
    fits = total + new <= capacity
    print("    does %-3d fit?       : %s" % (new, fits))


print("""
=================================================================================
PART 5 — data formats: CSV in a STRING
=================================================================================
The official document includes "manipulating common formats" but EXCLUDES parsing
files. In other words: you get a string or a list, never a file on disk.
You don't need the csv module: split and join are enough.

    line.split(",")         -> list of fields (always STRINGS)
    ",".join(fields)        -> back to the string
    text.split("\\n")        -> separate the lines

Remember to convert to int whatever you're going to compare as a number.
""")

text = "name,qty\nBolt,5\nNut,12\nScrew,3"
print("  raw text   :", repr(text))

lines = text.split("\n")
header = lines[0].split(",")
print("  header     :", header)

rows = []
for line in lines[1:]:
    fields = line.split(",")
    rows.append({"name": fields[0], "qty": int(fields[1])})   # int() is required
print("  rows       :", rows)

print("  sorted by qty desc:",
      [r["name"] for r in sorted(rows, key=lambda r: (-r["qty"], r["name"]))])

output = ",".join(header) + "\n" + "\n".join(
    "%s,%d" % (r["name"], r["qty"]) for r in rows)
print("  rebuilt    :", repr(output))


print("""
=================================================================================
PART 6 — lists of dicts: filtering, grouping, aggregating
=================================================================================
This is the other typical format: you get a list of records and are asked for
totals. What you already know is enough: a comprehension to filter, a dict to
group.
""")

sales = [
    {"region": "north", "product": "A", "amount": 100},
    {"region": "south", "product": "B", "amount": 200},
    {"region": "north", "product": "B", "amount": 50},
]

print("  filter          :", [v["product"] for v in sales if v["region"] == "north"])

by_region = {}
for v in sales:
    by_region[v["region"]] = by_region.get(v["region"], 0) + v["amount"]
print("  sum by region   :", by_region)
print("  top region      :", max(sorted(by_region), key=lambda r: by_region[r]))
print("  overall average :", sum(v["amount"] for v in sales) / len(sales))


print("""
=================================================================================
PART 7 — STACK: last in, first out
=================================================================================
An ordinary list is already a stack. No import needed.

    stack.append(x)   push
    stack.pop()       pop the LAST one
    stack[-1]         look without removing
    if not stack      check whether it's empty  <- pop() on an empty list raises

Used for undo, back history and balanced parentheses.
""")

stack = []
for x in ("a", "b", "c"):
    stack.append(x)
print("  stack        :", stack)
print("  pop()        :", stack.pop(), " -> leaves", stack)
print("  peek stack[-1]:", stack[-1], " -> still", stack)

print()
print("  typical example: undo")
state = "v0"
undo = []
for new in ("v1", "v2"):
    undo.append(state)      # save the previous one BEFORE changing it
    state = new
print("    current state:", state, " undo stack:", undo)
state = undo.pop()
print("    after an undo:", state, " undo stack:", undo)


print("""
=================================================================================
PART 8 — QUEUE: first in, first out
=================================================================================
Here deque is worth it, because list.pop(0) is slow (it shifts every element).

    from collections import deque
    queue.append(x)     enqueue on the right
    queue.popleft()     dequeue from the left
    queue[0]            look at the next one without removing it
    deque(maxlen=N)     sliding window: when full, it drops the oldest

Used for turns, buffers and "the last N events".
""")

queue = deque()
for x in ("t1", "t2", "t3"):
    queue.append(x)
print("  queue       :", list(queue))
print("  popleft()   :", queue.popleft(), " -> leaves", list(queue))
print("  next        :", queue[0])

print()
print("  sliding window over the last 3:")
window = deque(maxlen=3)
for x in range(1, 6):
    window.append(x)
    print("    after adding %d -> %s" % (x, list(window)))


print("""
=================================================================================
SUMMARY
=================================================================================
HIERARCHIES
    keep a FLAT dict path -> record, never a tree
    p.rsplit("/", 1)                     folder and name
    k.startswith(folder + "/")           is it inside?  (the trailing slash matters)
    sum(v["size"] for k,v in d.items() if k.startswith(pref))
    check the capacity BEFORE writing

FORMATS
    line.split(",")  /  ",".join(fields)  /  text.split("\\n")
    int(field) before comparing as a number
    grouping: d[key] = d.get(key, 0) + value

STACK / QUEUE
    list:  append / pop() / [-1]         -> stack (LIFO)
    deque: append / popleft() / [0]      -> queue (FIFO)
    deque(maxlen=N)                      -> sliding window
    check whether it's empty before removing

Off you go: hierarchies_formats.py
=================================================================================
""")
