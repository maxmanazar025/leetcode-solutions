"""LeetCode 703 — Kth Largest Element in a Stream (Easy).

``KthLargest(k, nums)`` starts with the scores in ``nums``; ``add(val)``
adds one more score and returns the k-th largest score seen so far
(k-th in sorted order, duplicates counted separately).

Approach: a min-heap that keeps only the ``k`` largest values.
The smallest of the top ``k`` is the k-th largest overall, and a min-heap
keeps it at index 0. A new value smaller than that can never become
one of the top ``k`` again, so it is dropped.

Complexity
----------
__init__: O(n log k)  — n pushes into a heap of size at most k.
add:      O(log k)
Space:    O(k)        — only k values are kept, however long the stream.
"""

from __future__ import annotations

import heapq
from typing import Any


class KthLargest:
    """Tracks the k-th largest value of a growing stream with a size-k min-heap."""

    __slots__ = ("_k", "_heap")

    def __init__(self, k: int, nums: list[int]) -> None:
        """Start the stream with ``nums``. O(n log k).

        Raises:
            ValueError: if ``k`` is not positive.
        """
        if k < 1:
            raise ValueError("k must be positive")
        self._k = k
        self._heap: list[int] = []
        for num in nums:
            self._push(num)

    def _push(self, val: int) -> None:
        """Add ``val`` while keeping only the k largest values. O(log k)."""
        if len(self._heap) < self._k:
            heapq.heappush(self._heap, val)
        elif val > self._heap[0]:
            # Replace the current k-th largest in one sift instead of push + pop.
            heapq.heapreplace(self._heap, val)

    def add(self, val: int) -> int:
        """Add ``val`` to the stream and return the k-th largest value. O(log k).

        LeetCode guarantees at least ``k`` values exist when ``add`` returns.
        """
        self._push(val)
        return self._heap[0]


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "KthLargest":
        raise ValueError("the first operation must be the constructor")
    tracker = KthLargest(*arguments[0])
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(tracker, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["KthLargest", "add", "add", "add", "add", "add"]
    args = [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
    assert run(ops, args) == [None, 4, 5, 5, 8, 8]

    # Example 2 from the problem statement (duplicates count separately).
    ops = ["KthLargest", "add", "add", "add", "add"]
    args = [[4, [7, 7, 7, 7, 8, 3]], [2], [10], [9], [9]]
    assert run(ops, args) == [None, 7, 7, 7, 8]

    # Fewer than k starting values: the heap fills up on add.
    t = KthLargest(1, [])
    assert (t.add(-3), t.add(-2), t.add(-4), t.add(0)) == (-3, -2, -2, 0)

    # Randomised cross-check against sorting everything seen so far.
    rng = random.Random(703)
    for _ in range(400):
        k = rng.randint(1, 8)
        start = [rng.randint(-20, 20) for _ in range(rng.randint(max(0, k - 1), 15))]
        t, seen = KthLargest(k, start), list(start)
        for _ in range(rng.randint(1, 40)):
            v = rng.randint(-20, 20)
            seen.append(v)
            assert t.add(v) == sorted(seen, reverse=True)[k - 1]

    print("703 Kth Largest Element in a Stream: all checks passed")
