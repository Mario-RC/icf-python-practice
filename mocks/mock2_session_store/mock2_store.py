# MOCK 2 — write your implementation here. Timer: 90:00.
# Read all 5 levels in mock2_test_store.py first (6 min max).
# Run:  python -m unittest mock2_test_store.py -v


class SessionStore:
    def __init__(self):
        # TODO: implement this method
        pass

    def set(self, timestamp, key, value, ttl=None):
        """
        Stores `value` under `key`, replacing any previous value AND ttl.
        If `ttl` is an int the key stops being alive at exactly `timestamp+ttl`.
        If `ttl` is None the key never expires.
        Returns None.
        """
        # TODO: implement this method
        pass

    def get(self, timestamp, key):
        """
        Current value of `key`, or None if it does not exist, has expired,
        or has been deleted.
        """
        # TODO: implement this method
        pass

    def delete(self, timestamp, key):
        """
        Removes `key`.
        True if a live key was removed, False otherwise.
        """
        # TODO: implement this method
        pass

    def get_at(self, timestamp, key, at):
        """
        The value `key` held at instant `at`, honouring the expiry in force
        back then and any deletion. None if it did not exist at that instant.
        """
        # TODO: implement this method
        pass

    def scan(self, timestamp, prefix):
        """
        Pairs (key, value) of all LIVE keys starting with `prefix`,
        sorted by key ascending. An empty prefix matches every key.
        """
        # TODO: implement this method
        pass

    def count(self, timestamp, prefix):
        """
        How many live keys start with `prefix`.
        """
        # TODO: implement this method
        pass

    def begin(self, timestamp):
        """
        Opens a transaction. Operations inside it are not visible to
        get/scan/count until commit. No nesting.
        """
        # TODO: implement this method
        pass

    def commit(self, timestamp):
        """
        Applies every pending operation.
        False if no transaction is open.
        """
        # TODO: implement this method
        pass

    def rollback(self, timestamp):
        """
        Discards every pending operation.
        False if no transaction is open.
        """
        # TODO: implement this method
        pass
