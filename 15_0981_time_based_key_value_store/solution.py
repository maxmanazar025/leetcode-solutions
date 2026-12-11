"""LeetCode 981 — Time Based Key-Value Store (Medium).

A key-value store that keeps every version of a value:

* ``set(key, value, timestamp)`` — store ``value`` for ``key`` at ``timestamp``;
* ``get(key, timestamp)``        — return the value set at the largest
  timestamp ``<= timestamp``, or ``""`` if there is none.

LeetCode guarantees that ``set`` timestamps are strictly increasing, so each
key's history is appended already sorted.

Approach: ``dict[key, list of (timestamp, value)]`` + binary search.
``set`` appends in O(1). ``get`` uses ``bisect_right`` on the timestamps to
find the first entry *after* the requested time; the entry just before it is
the answer.

Complexity (n = number of versions stored for the key)
----------
set:   O(1)
get:   O(log n)
Space: O(total number of set calls)
"""

from __future__ import annotations

from bisect import bisect_right
from typing import Any


class TimeMap:
    """Versioned key-value store with "value as of time t" lookups."""

    __slots__ = ("_times", "_values")

    def __init__(self) -> None:
        """Create an empty store. O(1)."""
        # Two parallel lists per key: bisect works directly on the timestamps,
        # with no tuple comparisons and no key= function.
        self._times: dict[str, list[int]] = {}
        self._values: dict[str, list[str]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        """Store ``value`` for ``key`` at ``timestamp``. O(1).

        Raises:
            ValueError: if ``timestamp`` is not larger than the key's last one
                (the sorted-history invariant ``get`` relies on).
        """
        times = self._times.setdefault(key, [])
        if times and timestamp <= times[-1]:
            raise ValueError("timestamps for a key must be strictly increasing")
        times.append(timestamp)
        self._values.setdefault(key, []).append(value)

    def get(self, key: str, timestamp: int) -> str:
        """Return the value of ``key`` as of ``timestamp``, or ``""``. O(log n)."""
        times = self._times.get(key)
        if not times:
            return ""
        index = bisect_right(times, timestamp)  # first version newer than timestamp
        if index == 0:
            return ""  # every version is newer than the requested time
        return self._values[key][index - 1]


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "TimeMap":
        raise ValueError("the first operation must be the constructor")
    store = TimeMap()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(store, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["TimeMap", "set", "get", "get", "set", "get", "get"]
    args = [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3],
            ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
    assert run(ops, args) == [None, None, "bar", "bar", None, "bar2", "bar2"]

    # Unknown key, and a time before the first version, both give "".
    s = TimeMap()
    s.set("love", "high", 10)
    s.set("love", "low", 20)
    assert (s.get("hate", 15), s.get("love", 5)) == ("", "")
    assert (s.get("love", 10), s.get("love", 15), s.get("love", 20), s.get("love", 25)) == (
        "high", "high", "low", "low")

    # Keys keep separate histories.
    s.set("a", "x", 1)
    assert (s.get("a", 100), s.get("love", 1)) == ("x", "")

    # Out-of-order timestamps are rejected instead of breaking binary search.
    try:
        s.set("love", "mid", 15)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")

    # Randomised cross-check against a linear scan of every version.
    rng = random.Random(981)
    for _ in range(300):
        s, history, clock = TimeMap(), {}, 0
        for _ in range(rng.randint(1, 60)):
            key = rng.choice("ab")
            if rng.random() < 0.5:
                clock += rng.randint(1, 3)
                value = f"v{clock}"
                s.set(key, value, clock)
                history.setdefault(key, []).append((clock, value))
            else:
                t = rng.randint(0, clock + 2)
                expected = next((v for ts, v in reversed(history.get(key, [])) if ts <= t), "")
                assert s.get(key, t) == expected

    print("981 Time Based Key-Value Store: all checks passed")
