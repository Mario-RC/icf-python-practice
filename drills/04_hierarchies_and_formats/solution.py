"""DRILLS 04 — REFERENCE SOLUTION. Don't open it until you're done."""

from collections import deque


def split_parent(path):
    return tuple(path.rsplit("/", 1))


def ancestors(path):
    parts = [s for s in path.split("/") if s]
    out, acc = [], ""
    for seg in parts[:-1]:
        acc += "/" + seg
        out.append(acc)
    return out


def in_folder(path, folder):
    return path.startswith(folder + "/")


def folder_size(files, folder):
    return sum(size for p, size in files.items() if in_folder(p, folder))


def sizes_by_folder(files):
    out = {}
    for path, size in files.items():
        for folder in ancestors(path):
            out[folder] = out.get(folder, 0) + size
    return out


def largest_folders(files, k):
    sizes = sizes_by_folder(files)
    return sorted(sizes, key=lambda f: (-sizes[f], f))[:k]


def parse_csv(text):
    lines = text.split("\n")
    header = lines[0].split(",")
    rows = []
    for line in lines[1:]:
        fields = line.split(",")
        rows.append({h: v for h, v in zip(header, fields)})
    return rows


def to_csv(rows, columns):
    out = [",".join(columns)]
    for r in rows:
        out.append(",".join(str(r[c]) for c in columns))
    return "\n".join(out)


def sum_by(rows, group_key, value_key):
    out = {}
    for r in rows:
        out[r[group_key]] = out.get(r[group_key], 0) + r[value_key]
    return out


def balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return not stack


class UndoStack:
    def __init__(self, initial):
        self.value = initial
        self.stack = []

    def set(self, value):
        self.stack.append(self.value)
        self.value = value

    def get(self):
        return self.value

    def undo(self):
        if not self.stack:
            return False
        self.value = self.stack.pop()
        return True


def recent_events(events, window, now):
    q = deque()
    for ts, eid in events:
        if now - window <= ts <= now:
            q.append(eid)
    return list(q)
