"""
=================================================================================
LESSON: SORTING IN PYTHON
=================================================================================
Run it:  python lesson_sorting.py

Read it with the output alongside. There are nine parts, each building on the
previous one. The summary is at the end, and then you're ready for the drills.
=================================================================================
"""

print("""
=================================================================================
PART 1 — sorted() versus .sort()
=================================================================================
There are two ways to sort and they do different things:

    sorted(xs)   returns a NEW sorted list. xs is left untouched.
    xs.sort()    sorts xs IN PLACE and returns None.

Always use sorted(). .sort() bites you when you write
`ys = xs.sort()` and find out that ys is None.
""")

xs = [3, 1, 2]
new_list = sorted(xs)
print("  original xs      :", xs)
print("  sorted(xs)       :", new_list)

xs = [3, 1, 2]
returned = xs.sort()
print("  xs after .sort() :", xs)
print("  what it returned :", returned, "  <-- None, not a list")


print("""
=================================================================================
PART 2 — key= : sorting BY SOMETHING ELSE
=================================================================================
By default, sorted compares the elements with each other. For text that means
alphabetically, for numbers numerically. But you often want to sort by something
derived from the element.

    sorted(xs, key=function)

`key` takes ONE function. Python applies that function to each element and sorts
using the result.

THE IMPORTANT BIT, AND WHERE EVERYONE GETS CONFUSED:
the resulting list contains the ORIGINAL ELEMENTS, not the results of the
function. The function only decides the order; it doesn't transform anything.
""")

words = ["pineapple", "kiwi", "avocado"]
print("  no key             :", sorted(words), "  <- alphabetical")
print("  key=len            :", sorted(words, key=len), "  <- by length")
print("  the lengths are    :", [len(w) for w in words])
print("  notice: you get the whole words, not the numbers 4, 7, 9")


print("""
=================================================================================
PART 3 — lambda: writing the function right there
=================================================================================
`key=len` works because len is already a function. But you usually need something
that doesn't exist yet, such as "the second element of the tuple". That's what
lambda is for: a one-line function with no name.

    lambda x: x[1]
    ^^^^^^ ^  ^^^^
    |      |  what it returns
    |      the parameter
    the keyword

It is exactly equivalent to:

    def whatever(x):
        return x[1]

`x` is the name you give to "each element that comes my way". You can call it
anything you like.
""")

pairs = [("ann", 5), ("luke", 9), ("beth", 2)]
print("  data               :", pairs)
print("  key=lambda x: x[0] :", sorted(pairs, key=lambda x: x[0]), "  <- by name")
print("  key=lambda x: x[1] :", sorted(pairs, key=lambda x: x[1]), "  <- by score")


print("""
=================================================================================
PART 4 — descending order
=================================================================================
Two ways:

    sorted(xs, reverse=True)              flips the result
    sorted(xs, key=lambda x: -x[1])       sorts by the NEGATED number

With a single criterion both are equally good. Part 6 shows why the second one
is what you need almost every time.

The negation trick: if 9 is greater than 5, then -9 is LESS than -5. Sorting the
negatives in ascending order puts the originals in descending order.
""")

print("  data                     :", pairs)
print("  reverse=True             :", sorted(pairs, key=lambda x: x[1], reverse=True))
print("  negated key              :", sorted(pairs, key=lambda x: -x[1]))
print("  the negated scores are   :", [-p[1] for p in pairs], "-> sorted: [-9, -5, -2]")


print("""
=================================================================================
PART 5 — tuples as keys: TIE-BREAKERS
=================================================================================
This is the part that really matters in these exercises.

If `key` returns a TUPLE, Python compares the first element of the tuples.
Only on a tie does it look at the second. If that ties too, the third. Etc.

It's like sorting people by surname: you go by surname first, and only when two
people share it do you look at the first name.

    key=lambda x: (x[1], x[0])
                   ^^^^  ^^^^
                   1st   tie-breaker
""")

print("  how Python compares two standalone tuples:")
print("    (5, 'beth') < (9, 'ann')  ->", (5, "beth") < (9, "ann"), " because 5 < 9, the rest is irrelevant")
print("    (5, 'ann') < (5, 'beth')  ->", (5, "ann") < (5, "beth"), " tied at 5, 'ann' < 'beth' decides")

ties = [("ann", 5), ("luke", 9), ("beth", 5), ("zoe", 9)]
print()
print("  data                           :", ties)
print("  by score only                  :", sorted(ties, key=lambda x: x[1]))
print("  score, then name               :", sorted(ties, key=lambda x: (x[1], x[0])))
print("  ^ now the ties at 5 and at 9 come out in alphabetical order")


print("""
=================================================================================
PART 6 — MIXED directions: why we negate
=================================================================================
The real ICF case: score from HIGHEST to lowest and, on ties, name from A to Z.
Two criteria in OPPOSITE directions.

Here reverse=True no longer works, because it flips the WHOLE tuple at once: the
scores would come out right but the names backwards.

The solution: negate only the descending criterion.

    key=lambda x: (-x[1], x[0])
                   ^^^^^  ^^^^
                   desc   asc

You can't put a minus sign in front of text. If you ever need descending text
with an ascending number, you do it by sorting twice (see part 9).
In the ICF you hardly ever need to.
""")

print("  data                           :", ties)
print("  (x[1], x[0]) with reverse=True :", sorted(ties, key=lambda x: (x[1], x[0]), reverse=True))
print("  ^ scores right (9 first) but names BACKWARDS: zoe before luke")
print()
print("  (-x[1], x[0])                  :", sorted(ties, key=lambda x: (-x[1], x[0])))
print("  ^ scores from high to low AND names from A to Z. This is what you want.")


print("""
=================================================================================
PART 7 — sorting a dict
=================================================================================
Iterating over a dict gives you its KEYS. So sorted(d) sorts the keys.

To sort the keys by their VALUE, the key function receives a dict key and you use
d[k] to look at the value:

    sorted(d, key=lambda k: -d[k])
""")

d = {"ann": 5, "luke": 9, "beth": 5}
print("  d                        :", d)
print("  sorted(d)                :", sorted(d), "  <- keys in alphabetical order")
print("  by value desc, key asc   :", sorted(d, key=lambda k: (-d[k], k)))


print("""
=================================================================================
PART 8 — max and min: when you only want one
=================================================================================
max() and min() take the same key= as sorted. They also take default=, which is
what they return if the collection is empty.

Without default=, max() of something empty raises ValueError.

Tie-breaker trick: max returns the FIRST element it finds with the maximum value.
So if you pass it the collection already sorted alphabetically, you get the
tie-breaker for free.
""")

print("  max(d, key=d.get)              :", max(d, key=d.get))
print("  max({}, ..., default=None)     :", max({}, key=lambda k: 0, default=None))
print("  max(sorted(d), key=...)        :", max(sorted(d), key=lambda k: d[k]))
try:
    max({})
except ValueError as e:
    print("  max({}) without default        : ValueError:", e)


print("""
=================================================================================
PART 9 — two details that save you time
=================================================================================
A) key= accepts any function, not just a lambda.
   To convert to a number: key=int  (no lambda, no parentheses)

B) sorted is STABLE: elements that tie keep their previous order.
   So you can sort in two passes if the tuple gets complicated:
   sort by the LEAST important criterion first, then by the main one.
""")

numbers = ["10", "9", "2", "33"]
print("  A) no key             :", sorted(numbers), "  <- alphabetical: '10' before '9'")
print("     key=int            :", sorted(numbers, key=int))
print()
print("  B) two passes are equivalent to the tuple (-score, name):")
step1 = sorted(ties, key=lambda x: x[0])               # least important first
step2 = sorted(step1, key=lambda x: -x[1])             # main criterion second
print("     result             :", step2)


print("""
=================================================================================
SUMMARY — what you need to have automated
=================================================================================

    sorted(xs, key=lambda x: (-x[1], x[0]))     # number desc, text asc
    sorted(d,  key=lambda k: (-d[k], k))        # dict keys by value
    sorted(xs, key=int)                         # numeric strings
    sorted(objs, key=lambda o: (-o.qty, o.name))# objects, by attribute
    max(d, key=d.get, default=None)             # the largest, safe when empty

    - key returns WHAT to sort by; the output holds the original elements
    - tuple in key = tie-breakers, from left to right
    - reverse=True flips EVERYTHING -> for mixed directions, negate the number
    - sorted returns a new list; .sort() returns None

Off you go: sorting.py
=================================================================================
""")
