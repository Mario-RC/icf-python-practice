# icf-python-practice

Python practice material in the style of the *Industry Coding Framework* (ICF): a class that grows level by level, with visible tests. Standard library only, Python 3.10 or later.

## Usage

```bash
python run.py                 # check every reference solution
python run.py mock4           # run the tests against the working file (empty at first)
python run.py mock4 --mine    # run the tests against my_solution.py
python run.py mock4 --ref     # run the tests against solution.py
```

The lessons are runnable and print what they explain as they go:

```bash
python drills/02_sorting_and_classes/lesson_sorting.py
```

## What's in each folder

| File | Contents |
|---|---|
| `lesson*.py` | runnable explanation (`drills/` only) |
| `sorting.py`, `mock1_inventory.py`, etc. | exercise with empty functions |
| `*_test*.py` | tests (and the full spec, in `mocks/`) |
| `solution.py` | reference solution |
| `my_solution.py` | my own implementation (`mocks/` only) |

## Drills

| Exercise | Topic | Tests |
|---|---|---|
| `dicts` | `dict`, `set`, `list`, `defaultdict`, `Counter` | 15 |
| `sorting` | `sorted` with `key`, tuples and tie-breakers | 8 |
| `registry` | classes, state, shallow and deep copies | 15 |
| `strings` | strings, prefixes and expiry (TTL) | 14 |
| `hierarchies` | paths and folders, CSV in a string, stacks and queues | 13 |

## Mocks

Designed to take 90 minutes each.

| Exercise | Scenario | Levels | Key idea | Tests | My solution |
|---|---|---|---|---|---|
| `mock1` | inventory | 5 | TTL, backup and restore | 25 | 25/25 |
| `mock2` | key-value store | 5 | version history and transactions | 30 | not finished |
| `mock4` | support tickets | 5 | action log, state at a point in time | 28 | 28/28 |

## Recurring patterns

- **State:** a dict of dicts, `id -> {"field": value}`. Adding a field takes one line.
- **Existence:** a single helper (`_live`, `_open`) that every method goes through.
- **Ranking:** `sorted(ids, key=lambda i: (-value[i], i))[:k]`.
- **A level adds a field:** the old method delegates to the new one, so there is only one write path.
- **"What was the value at time X?":** store changes or versions with their timestamp.
- **"Go back to time X":** store copies with `deepcopy`, both when saving and when restoring.

## Credits

The exercises, tests, lessons and reference solutions were generated with Claude.

Unofficial practice material, not affiliated with CodeSignal.
