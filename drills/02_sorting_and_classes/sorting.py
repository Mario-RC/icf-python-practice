"""
DRILLS 02 — SORTING WITH TIE-BREAKERS

Check:  python sorting_test.py

This is the drill set with the best payoff. In the ICF, level 4 ALWAYS asks for
"the k largest" or "search by prefix", and ALWAYS with a tie-breaker. If this is
automatic, level 4 takes five minutes.

THE ONLY THING YOU NEED TO KNOW:

    sorted(collection, key=function)

`key` receives an element and returns the value to sort it by. If you return a
TUPLE, Python compares the first element; if they tie, the second; and so on.

    sorted(xs, key=lambda x: (-x[1], x[0]))
                              ^^^^^  ^^^^
                              1st    tie-breaker

MIXED DIRECTIONS: `reverse=True` flips ALL the criteria at once, so it doesn't
help when one is descending and another ascending. The solution is to negate the
numeric criterion with a minus sign. Text can't be negated: you have to sort
twice (sorted is stable), but you hardly ever need to.

Run the tests every two functions.
"""


def top_scores(pairs):
    """
    Sorts players by score, highest first. On equal scores, by name in
    ascending alphabetical order.

    :param pairs: list[tuple[str, int]]  -- (name, score)
    :return: list[str]  -- just the names, already sorted

    Example:
        [("ann", 5), ("luke", 9), ("beth", 5)]
        ->  ["luke", "ann", "beth"]
        []  ->  []
    """
    # TODO: implement this method
    pass


def sort_three(rows):
    """
    Three criteria, in this order of priority:
        1) score, highest first
        2) date, lowest first (oldest first)
        3) name, ascending alphabetical

    :param rows: list[tuple[str, int, int]]  -- (name, score, date)
    :return: list[str]  -- just the names

    Example:
        [("ann", 5, 30), ("luke", 5, 10), ("beth", 9, 99), ("zoe", 5, 10)]
        ->  ["beth", "luke", "zoe", "ann"]
    """
    # TODO: implement this method
    pass


def top_k_words(words, k):
    """
    Counts the words and returns the k most frequent ones.
    Tie-breaker: by word, in ascending alphabetical order.

    TRAP: Counter.most_common() does NOT break ties alphabetically, it breaks
    them by insertion order. Count with Counter if you like, but SORT yourself.

    :param words: list[str]
    :param k: int
    :return: list[str]  -- at most k words; if there are fewer, all of them

    Example:
        ["sun","sea","sun","moon","sea","zoo"], k=2  ->  ["sea", "sun"]
        ["b","a"], k=5                              ->  ["a", "b"]
        anything, k=0                               ->  []
    """
    # TODO: implement this method
    pass


def sort_keys_by_value(d):
    """
    Returns the keys of the dict sorted by their value, highest first.
    Tie-breaker: by key, ascending alphabetical.

    :param d: dict[str, int]
    :return: list[str]

    Example:
        {"ann": 5, "luke": 9, "beth": 5}  ->  ["luke", "ann", "beth"]
        {}  ->  []
    """
    # TODO: implement this method
    pass


def max_by_value(d):
    """
    Returns the key with the highest value. If several tie, the alphabetically
    smallest one. If the dict is empty, returns None WITHOUT raising.

    Hint: `max` accepts `key=` and `default=`.

    :param d: dict[str, int]
    :return: str | None

    Example:
        {"ann": 5, "luke": 9}   ->  "luke"
        {"beth": 5, "ann": 5}   ->  "ann"
        {}                      ->  None
    """
    # TODO: implement this method
    pass


def sort_numeric_strings(xs):
    """
    Sorts a list of strings that contain numbers, but comparing them as
    NUMBERS, not as text.

    Notice: alphabetically "10" comes before "9", because "1" is compared
    with "9". The output is still made of strings.

    :param xs: list[str]  -- all convertible to int
    :return: list[str]

    Example:
        ["10", "9", "2", "33"]  ->  ["2", "9", "10", "33"]
    """
    # TODO: implement this method
    pass


def sort_versions(xs):
    """
    Sorts versions such as "1.2.10". They are compared by their numeric parts:
    the first number first, then the second on a tie, then the third.
    Every version has exactly three parts.

    Hint: if `key` returns a tuple of ints, Python already compares element by
    element for you.

    :param xs: list[str]
    :return: list[str]

    Example:
        ["1.2.10", "1.10.2", "1.2.3"]  ->  ["1.2.3", "1.2.10", "1.10.2"]
    """
    # TODO: implement this method
    pass


class Item:
    """Helper class for the next drill. Do NOT modify it."""

    def __init__(self, name, qty):
        self.name = name
        self.qty = qty

    def __repr__(self):
        return f"Item({self.name!r}, {self.qty})"


def sort_items(items):
    """
    Sorts Item objects by quantity, highest first, breaking ties by ascending
    name. The objects do NOT define their own comparison, so you have to tell
    `sorted` what to look at, using `key`.

    Attributes are accessed with a dot: item.name, item.qty

    :param items: list[Item]
    :return: list[str]  -- the names, sorted

    Example:
        [Item("ann",5), Item("luke",9), Item("beth",5)]
        ->  ["luke", "ann", "beth"]
    """
    # TODO: implement this method
    pass
