"""
DRILLS 01 — DICTS, SETS AND LISTS. Write here, with the reference closed.

Check:  python dict_set_list_test.py

Every function carries its spec in the docstring, with examples, just like the
mocks. The tests are the source of truth: if the docstring doesn't settle a
question, look it up in dict_set_list_test.py.

DRILL RULE: when a function name mentions a tool (get, defaultdict, counter,
setdefault...), you MUST use that tool. The goal isn't to solve the problem,
it's to make each idiom automatic on its own.

Run the tests every two or three functions. Not just at the end.
"""

# The imports you need go here. Work out which ones before you peek.


# =============================================================================
# DRILL 1 — Counting frequencies. Three versions of the same thing.
# =============================================================================

def freq_get(words):
    """
    Counts how many times each word appears in the list.
    REQUIRED: use a plain dict and the .get() method

    :param words: list[str]
    :return: dict[str, int]

    Example:
        ["sun", "moon", "sun"]  ->  {"sun": 2, "moon": 1}
        []                      ->  {}
    """
    # TODO: implement this method
    pass


def freq_defaultdict(words):
    """
    Same as freq_get.
    REQUIRED: use collections.defaultdict
    Returns a plain dict, not a defaultdict.

    :param words: list[str]
    :return: dict[str, int]
    """
    # TODO: implement this method
    pass


def freq_counter(words):
    """
    Same again, in a single line.
    REQUIRED: use collections.Counter

    :param words: list[str]
    :return: dict[str, int]  (a Counter is fine: it's a dict subclass)
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 2 — Grouping pairs into lists
# =============================================================================

def group_setdefault(pairs):
    """
    Groups a list of (category, name) pairs into a dict where each category
    points to the list of its names, IN ORDER OF APPEARANCE.
    REQUIRED: use the .setdefault() method

    :param pairs: list[tuple[str, str]]
    :return: dict[str, list[str]]

    Example:
        [("fruit","pear"), ("vegetable","cabbage"), ("fruit","plum")]
        ->  {"fruit": ["pear", "plum"], "vegetable": ["cabbage"]}
        []  ->  {}
    """
    # TODO: implement this method
    pass


def group_defaultdict(pairs):
    """
    Same as group_setdefault.
    REQUIRED: use collections.defaultdict
    Returns a plain dict.

    :param pairs: list[tuple]
    :return: dict[Any, list]

    Example:
        [("a",1), ("b",2), ("a",3)]  ->  {"a": [1, 3], "b": [2]}
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 3 — Inverted index
# =============================================================================

def invert(d):
    """
    Given a dict of key -> list of values, returns the inverse: each value
    points to the list of keys that contained it.
    Keys appear in each list in the order they are met while iterating.
    A key whose list is empty contributes nothing to the result.

    :param d: dict[str, list[str]]
    :return: dict[str, list[str]]

    Example:
        {"k1": ["x","y"], "k2": ["y","z"], "k3": []}
        ->  {"x": ["k1"], "y": ["k1","k2"], "z": ["k2"]}
        {}  ->  {}
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 4 — Walking and pruning a two-level dict
# =============================================================================

def sum_leaves(d):
    """
    Adds up every second-level value of a nested dict.

    :param d: dict[str, dict[str, int]]
    :return: int

    Example:
        {"a": {"x":1, "y":2}, "b": {"z":10}, "c": {}}  ->  13
        {}  ->  0
    """
    # TODO: implement this method
    pass


def prune_empty(d):
    """
    Deletes the keys whose inner dict is EMPTY (has no keys at all).
    CAREFUL: an inner dict holding zeros is NOT empty; {"z": 0} stays.

    Modifies the dict it receives IN PLACE (the original must end up changed).
    Also returns that same dict.

    :param d: dict[str, dict]
    :return: dict[str, dict]  (the same object, already modified)

    Example:
        {"a": {"x":1}, "b": {}, "c": {"z":0}, "d": {}}
        ->  {"a": {"x":1}, "c": {"z":0}}
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 5 — Deduplicating while preserving order
# =============================================================================

def dedupe(xs):
    """
    Removes repeated elements, keeping the order of FIRST appearance.
    REQUIRED: use a helper set as the "already seen". The output is a list.

    :param xs: list
    :return: list

    Example:
        [3, 1, 3, 2, 1, 4]  ->  [3, 1, 2, 4]
        []                  ->  []
    """
    # TODO: implement this method
    pass


def dedupe_oneliner(xs):
    """
    Same thing in ONE line, with no loops and no helper set.
    Hint: there is a type that doesn't allow repeated keys, preserves insertion
    order, and has a class-level constructor that builds one from an iterable.

    :param xs: list
    :return: list
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 6 — Set operations
# =============================================================================

def three_sets(a, b, c):
    """
    Returns three sets, in this order:
      1) the elements that are in ALL THREE
      2) the elements that are in ANY of them
      3) the elements that are in `a` and in NEITHER of the other two

    Don't modify the sets you receive.

    :param a: set
    :param b: set
    :param c: set
    :return: tuple[set, set, set]

    Example:
        a={1,2,3,4}  b={2,3,5}  c={3,4,6}
        ->  ({3}, {1,2,3,4,5,6}, {1})
    """
    # TODO: implement this method
    pass


def three_dict_keys(da, db, dc):
    """
    Same as three_sets, but starting from three dicts and working on their
    KEYS. The dict values are irrelevant.
    Returns real sets (wrap them in set() at the end).

    :param da: dict
    :param db: dict
    :param dc: dict
    :return: tuple[set, set, set]

    Example:
        da={"p":1,"q":1,"r":1}  db={"q":1,"r":1,"s":1}  dc={"r":1,"s":1}
        ->  ({"r"}, {"p","q","r","s"}, {"p"})
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 7 — Safe deletion and decrement-and-delete
# =============================================================================

def safe_pop(d, k):
    """
    Deletes key `k` from the dict and returns its value.
    If the key doesn't exist, returns None WITHOUT raising anything.
    Do it in ONE line.

    :param d: dict
    :param k: key
    :return: the deleted value, or None

    Example:
        d={"a":1}, k="a"     ->  returns 1,    d becomes {}
        d={},      k="nope"  ->  returns None, d stays {}
    """
    # TODO: implement this method
    pass


def decrement(counts, k):
    """
    Subtracts 1 from the counter of key `k`. If the counter reaches 0, the key
    disappears from the dict. Modifies the dict IN PLACE.

    :param counts: dict[Any, int]
    :param k: key
    :return: True if it was decremented, False if the key didn't exist

    Example:
        counts={"a":2,"b":1}, k="a"  ->  True,  counts becomes {"a":1, "b":1}
        counts={"a":1},       k="a"  ->  True,  counts becomes {}
        counts={"a":1},       k="zz" ->  False, counts stays {"a":1}
    """
    # TODO: implement this method
    pass


# =============================================================================
# DRILL 8 — Flattening a nested dict
# =============================================================================

def flatten(d):
    """
    Turns a two-level dict into a list of three-element tuples.
    The order is iteration order: first every pair of the first inner dict,
    then those of the second, and so on.

    :param d: dict[str, dict[str, int]]
    :return: list[tuple[str, str, int]]

    Example:
        {"o1": {"i1":1, "i2":2}, "o2": {"i3":3}}
        ->  [("o1","i1",1), ("o1","i2",2), ("o2","i3",3)]
        {}  ->  []
    """
    # TODO: implement this method
    pass
