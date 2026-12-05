"""LeetCode 295 — Find Median from Data Stream (Hard).

Support ``addNum(num)`` on a stream of integers and ``findMedian()`` of all
numbers seen so far.

Approach: two heaps.
``_low`` is a max-heap (stored negated) with the smaller half, ``_high`` is a
min-heap with the larger half. Invariants after every ``addNum``:

1. every element of ``_low`` <= every element of ``_high``;
2. ``len(_low) == len(_high)`` or ``len(_low) == len(_high) + 1``.

The median is therefore always at the heap tops.

Complexity
----------
addNum:     O(log n)
findMedian: O(1)
Space:      O(n)
"""

from __future__ import annotations

from heapq import heappush, heappushpop
from typing import Any


class MedianFinder:
    """Running median over a stream, kept in two balanced heaps."""

    __slots__ = ("_low", "_high")

    def __init__(self) -> None:
        """Create an empty finder. O(1)."""
        self._low: list[int] = []   # max-heap via negation: smaller half
        self._high: list[int] = []  # min-heap: larger half

    def addNum(self, num: int) -> None:  # noqa: N802 (LeetCode API name)
        """Add ``num`` to the stream. O(log n)."""
        if len(self._low) == len(self._high):
            # _low must grow: route num through _high, move its minimum down.
            heappush(self._low, -heappushpop(self._high, num))
        else:
            # _high must grow: route num through _low, move its maximum up.
            heappush(self._high, -heappushpop(self._low, -num))

    def findMedian(self) -> float:  # noqa: N802 (LeetCode API name)
        """Return the median of all added numbers. O(1).

        Raises:
            IndexError: if no number has been added yet.
        """
        if len(self._low) > len(self._high):
            return float(-self._low[0])
        return (-self._low[0] + self._high[0]) / 2


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "MedianFinder":
        raise ValueError("the first operation must be the constructor")
    finder = MedianFinder()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(finder, name)(*args))
    return output


if __name__ == "__main__":
    import random
    from statistics import median

    # Example 1 from the problem statement.
    ops = ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
    args = [[], [1], [2], [], [3], []]
    assert run(ops, args) == [None, None, None, 1.5, None, 2.0]

    # Edge cases: single value, negatives, duplicates.
    f = MedianFinder()
    f.addNum(-5)
    assert f.findMedian() == -5.0
    for x in (-5, -5, 10):
        f.addNum(x)
    assert f.findMedian() == -5.0

    # Randomised cross-check against a brute-force median.
    rng = random.Random(295)
    for _ in range(300):
        f, seen = MedianFinder(), []
        for _ in range(rng.randint(1, 60)):
            x = rng.randint(-100_000, 100_000)
            f.addNum(x)
            seen.append(x)
            assert f.findMedian() == median(seen)

    print("295 Find Median from Data Stream: all checks passed")
