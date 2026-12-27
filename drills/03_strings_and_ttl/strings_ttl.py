"""
DRILLS 03 — STRINGS, PREFIXES AND EXPIRY

Check:  python strings_ttl_test.py

Ten exercises. The first six are standalone functions; the last four form a
class with expiry, a direct rehearsal for level 3 of the mocks.

Timer: 30 minutes for everything.
"""


# =============================================================================
# STRINGS AND PREFIXES
# =============================================================================

def split_path(path):
    """
    Splits a path into folder, base name and extension.
    The path always has at least one slash and the name always has a dot.

    :param path: str
    :return: tuple[str, str, str]  -- (folder, base, extension)

    Example:
        "/a/b/file.txt"  ->  ("/a/b", "file", "txt")
        "/x.tar.gz"      ->  ("", "x.tar", "gz")   <- only the LAST dot
    """
    # TODO: implement this method
    pass


def filter_prefix(names, prefix):
    """
    The names that start with `prefix`, in the same order they came in.

    :param names: list[str]
    :param prefix: str
    :return: list[str]

    Example:
        ["Bolt-M3","Nut","Bolt-M4"], "Bolt"  ->  ["Bolt-M3", "Bolt-M4"]
        ["Bolt","Nut"], ""                   ->  ["Bolt", "Nut"]
        ["Bolt"], "Screw"                    ->  []
    """
    # TODO: implement this method
    pass


def filter_any_prefix(names, prefixes):
    """
    The names that start with ANY of the given prefixes.
    Hint: startswith accepts a tuple.

    :param names: list[str]
    :param prefixes: list[str]
    :return: list[str]  -- in the original order

    Example:
        ["Bolt","Nut","Screw"], ["Bo","Nu"]  ->  ["Bolt", "Nut"]
        ["Bolt"], []                         ->  []
    """
    # TODO: implement this method
    pass


def count_by_extension(paths):
    """
    Counts how many files there are of each extension.
    The extension is whatever comes after the LAST dot. A name with no dot
    counts as extension "" (empty string).

    :param paths: list[str]
    :return: dict[str, int]

    Example:
        ["a.txt", "b.txt", "c.md", "README"]
        ->  {"txt": 2, "md": 1, "": 1}
    """
    # TODO: implement this method
    pass


def search_records(records, prefix):
    """
    Two steps: filter and sort.

    Returns the KEYS of the records whose "name" field starts with `prefix`,
    sorted by "qty" descending and, on ties, by key ascending.

    :param records: dict[str, dict]  -- key -> {"name": str, "qty": int}
    :param prefix: str
    :return: list[str]

    Example:
        {"c": {"name":"Bolt-M4","qty":5},
         "b": {"name":"Bolt-M3","qty":9},
         "a": {"name":"Nut","qty":5}}
        prefix="Bolt"  ->  ["b", "c"]
        prefix="Screw" ->  []
    """
    # TODO: implement this method
    pass


def group_by_folder(paths):
    """
    Groups paths by their folder. The folder is everything before the last
    slash. The names in each folder keep their order of appearance.

    :param paths: list[str]
    :return: dict[str, list[str]]

    Example:
        ["/a/x.txt", "/b/y.txt", "/a/z.md"]
        ->  {"/a": ["x.txt", "z.md"], "/b": ["y.txt"]}
    """
    # TODO: implement this method
    pass


# =============================================================================
# EXPIRY — rehearsal for level 3 of the mocks
# =============================================================================

class Cache:
    """
    A key -> value store with optional expiry.

    Every method receives a `timestamp` (int, increasing).
    An expired key behaves EXACTLY as if it didn't exist.
    """

    def __init__(self):
        """
        Think about what to store: for each key you need its value and the
        absolute instant when it stops being alive (or a "never expires" marker).
        """
        # TODO: implement this method
        pass

    def set(self, timestamp, key, value, ttl=None):
        """
        Stores or OVERWRITES the key. When overwriting, the new ttl replaces
        the previous one (even if the new one is None: the key then never
        expires).

        If `ttl` is an int, the key stops being alive at the exact instant
        `timestamp + ttl`. That is: at `timestamp + ttl` it is ALREADY gone.
        If `ttl` is None, it never expires.

        :param timestamp: int
        :param key: str
        :param value: anything
        :param ttl: int | None
        :return: None

        Example:
            set(1, "a", "x", ttl=10)  ->  alive up to and including ts=10; not at 11
        """
        # TODO: implement this method
        pass

    def get(self, timestamp, key):
        """
        Returns the value of the key, or None if it doesn't exist or has expired.

        :param timestamp: int
        :param key: str
        :return: value | None
        """
        # TODO: implement this method
        pass

    def delete(self, timestamp, key):
        """
        Deletes the key.

        :param timestamp: int
        :param key: str
        :return: True if a LIVE key was deleted,
                 False if it didn't exist or had already expired
        """
        # TODO: implement this method
        pass

    def keys(self, timestamp, prefix=""):
        """
        The LIVE keys that start with `prefix`, in ascending alphabetical
        order. With the default prefix ("") it returns every live key.

        :param timestamp: int
        :param prefix: str
        :return: list[str]

        Example:
            live keys "ab", "ac", "zz"
            keys(ts)        ->  ["ab", "ac", "zz"]
            keys(ts, "a")   ->  ["ab", "ac"]
        """
        # TODO: implement this method
        pass
