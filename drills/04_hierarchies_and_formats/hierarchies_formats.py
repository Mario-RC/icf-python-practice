"""
DRILLS 04 — HIERARCHIES, FORMATS, STACKS AND QUEUES

Check:  python hierarchies_formats_test.py

Twelve exercises. Timer: 30 minutes.
Run the tests every two or three functions.
"""

# imports here


# =============================================================================
# HIERARCHIES
# =============================================================================

def split_parent(path):
    """
    Splits a path into (folder, name). The path always starts with "/".
    If the file is at the root, the folder is "" (empty string).

    :param path: str
    :return: tuple[str, str]

    Example:
        "/docs/2026/a.txt"  ->  ("/docs/2026", "a.txt")
        "/a.txt"            ->  ("", "a.txt")
    """
    # TODO: implement this method
    pass


def ancestors(path):
    """
    Every folder that contains `path`, from the outermost to the innermost.
    The last segment of the path is the file and doesn't count.

    :param path: str
    :return: list[str]

    Example:
        "/docs/2026/a.txt"  ->  ["/docs", "/docs/2026"]
        "/a.txt"            ->  []
    """
    # TODO: implement this method
    pass


def in_folder(path, folder):
    """
    True if `path` is inside `folder` (at any depth).
    CAREFUL: "/docs2/x.txt" is NOT inside "/docs".

    :param path: str
    :param folder: str  -- no trailing slash
    :return: bool

    Example:
        ("/docs/a.txt", "/docs")        ->  True
        ("/docs/2026/a.txt", "/docs")   ->  True
        ("/docs2/a.txt", "/docs")       ->  False
        ("/docs", "/docs")              ->  False   (it's the folder, not inside it)
    """
    # TODO: implement this method
    pass


def folder_size(files, folder):
    """
    Total size of all the files inside `folder`, including subfolders.

    :param files: dict[str, int]  -- path -> size
    :param folder: str
    :return: int

    Example:
        {"/docs/a.txt": 100, "/docs/x/b.txt": 50, "/photos/c.jpg": 300}
        folder="/docs"  ->  150
        folder="/zzz"   ->  0
    """
    # TODO: implement this method
    pass


def sizes_by_folder(files):
    """
    Accumulated size of EACH folder that appears, including its subfolders.
    A folder adds up everything that hangs from it.

    :param files: dict[str, int]
    :return: dict[str, int]

    Example:
        {"/docs/a.txt": 100, "/docs/x/b.txt": 50}
        ->  {"/docs": 150, "/docs/x": 50}
        {}  ->  {}
    """
    # TODO: implement this method
    pass


def largest_folders(files, k):
    """
    The k folders with the largest accumulated size, sorted by size descending
    and, on ties, by name ascending.

    :param files: dict[str, int]
    :param k: int
    :return: list[str]

    Example:
        {"/a/f.txt": 100, "/b/f.txt": 100, "/b/x/f.txt": 5}
        k=2  ->  ["/b", "/a"]
    """
    # TODO: implement this method
    pass


# =============================================================================
# DATA FORMATS
# =============================================================================

def parse_csv(text):
    """
    Turns a CSV into a list of dicts. The first line is the header.
    Lines are separated by "\\n" and fields by ",".
    ALL values stay as STRINGS, with no conversion.

    :param text: str
    :return: list[dict]

    Example:
        "name,qty\\nBolt,5\\nNut,12"
        ->  [{"name": "Bolt", "qty": "5"}, {"name": "Nut", "qty": "12"}]
        "name,qty"  ->  []      (header only)
    """
    # TODO: implement this method
    pass


def to_csv(rows, columns):
    """
    The opposite: turns a list of dicts into a CSV.
    `columns` sets the column order and is also the header.
    Values are converted to str.

    :param rows: list[dict]
    :param columns: list[str]
    :return: str

    Example:
        [{"name": "Bolt", "qty": 5}], ["name", "qty"]
        ->  "name,qty\\nBolt,5"
        [], ["name"]  ->  "name"
    """
    # TODO: implement this method
    pass


def sum_by(rows, group_key, value_key):
    """
    Groups a list of dicts and adds up a numeric field.

    :param rows: list[dict]
    :param group_key: str  -- the field to group by
    :param value_key: str  -- the field to add up
    :return: dict

    Example:
        [{"r": "n", "v": 100}, {"r": "s", "v": 200}, {"r": "n", "v": 50}]
        group_key="r", value_key="v"  ->  {"n": 150, "s": 200}
    """
    # TODO: implement this method
    pass


# =============================================================================
# STACKS AND QUEUES
# =============================================================================

def balanced(s):
    """
    True if the parentheses, brackets and braces in `s` are balanced.
    All other characters are ignored.

    :param s: str
    :return: bool

    Example:
        "a(b[c]d)e"  ->  True
        "([)]"       ->  False
        "("          ->  False
        ")("         ->  False
        ""           ->  True
    """
    # TODO: implement this method
    pass


class UndoStack:
    """
    A value with an undo history.
    """

    def __init__(self, initial):
        """
        Stores the initial value. The undo stack starts empty.
        """
        # TODO: implement this method
        pass

    def set(self, value):
        """
        Changes the current value, saving the previous one so it can be undone.

        :return: None
        """
        # TODO: implement this method
        pass

    def get(self):
        """
        The current value.
        """
        # TODO: implement this method
        pass

    def undo(self):
        """
        Goes back to the previous value.

        :return: True if something was undone,
                 False if there was nothing to undo (the value doesn't change)
        """
        # TODO: implement this method
        pass


def recent_events(events, window, now):
    """
    The ids of the events that happened in the window [now - window, now],
    both ends included, in the same order they came in.

    :param events: list[tuple[int, str]]  -- (timestamp, id), already sorted
    :param window: int
    :param now: int
    :return: list[str]

    Example:
        [(1,"a"), (5,"b"), (9,"c")], window=5, now=10  ->  ["b", "c"]
        [(1,"a")], window=0, now=1                     ->  ["a"]
    """
    # TODO: implement this method
    pass
