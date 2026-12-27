"""Runs the tests of any exercise from the root of the repo.

    python run.py                  summary of everything (reference solutions)
    python run.py mock4            tests against your working file
    python run.py mock4 --mine     against my_solution.py
    python run.py mock4 --ref      against solution.py
"""

import importlib.util
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D1 = ROOT / "drills" / "01_dict_set_list"
D2 = ROOT / "drills" / "02_sorting_and_classes"
D3 = ROOT / "drills" / "03_strings_and_ttl"
D4 = ROOT / "drills" / "04_hierarchies_and_formats"
MOCKS = ROOT / "mocks"

# name -> (folder, working file, test file)
EXERCISES = {
    "dicts": (D1, "dict_set_list", "dict_set_list_test"),
    "sorting": (D2, "sorting", "sorting_test"),
    "registry": (D2, "registry", "registry_test"),
    "strings": (D3, "strings_ttl", "strings_ttl_test"),
    "hierarchies": (D4, "hierarchies_formats", "hierarchies_formats_test"),
    "mock1": (MOCKS / "mock1_inventory", "mock1_inventory", "mock1_test_inventory"),
    "mock2": (MOCKS / "mock2_session_store", "mock2_store", "mock2_test_store"),
    "mock4": (MOCKS / "mock4_tickets", "mock4_tickets", "mock4_test_tickets"),
}


def load(name, path):
    """Imports `path` under the module name `name`, which is the one the tests use."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def run(key, source=None, stream=None, verbosity=2):
    folder, work, tests = EXERCISES[key]
    path = folder / f"{source or work}.py"
    if not path.exists():
        sys.exit(f"{key}: {path.relative_to(ROOT)} does not exist")
    load(work, path)
    suite = unittest.defaultTestLoader.loadTestsFromModule(
        load(tests, folder / f"{tests}.py"))
    return unittest.TextTestRunner(stream=stream, verbosity=verbosity).run(suite)


def main(args):
    if not args:
        ok = True
        for key in EXERCISES:
            r = run(key, "solution", stream=io.StringIO(), verbosity=0)
            bad = len(r.failures) + len(r.errors)
            ok = ok and bad == 0
            print(f"{key:<14} {r.testsRun - bad}/{r.testsRun}")
        return 0 if ok else 1

    key, flags = args[0], args[1:]
    sources = {"--mine": "my_solution", "--ref": "solution"}
    if key not in EXERCISES or any(f not in sources for f in flags):
        print(__doc__)
        print("Exercises:", ", ".join(EXERCISES))
        return 2
    source = sources[flags[0]] if flags else None
    return 0 if run(key, source).wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
