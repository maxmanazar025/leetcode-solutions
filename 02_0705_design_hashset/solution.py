"""LeetCode 705 — Design HashSet (Easy).

Implement a set of integer keys without using any built-in hash table
(``set`` / ``dict``).

Approach: an array of buckets with separate chaining. Each bucket is a
plain list that holds the keys whose hash lands there. The table grows
(doubling, then rehashing) when the load factor exceeds 0.75, so chains
stay short.

Complexity
----------
Time:  O(1) average for ``add`` / ``remove`` / ``contains``;
       O(n) worst case if every key collides into one bucket.
       Resizing is O(n), but amortised over inserts it stays O(1).
Space: O(n + m) — n stored keys plus m buckets.
"""

from __future__ import annotations

from typing import Any


class MyHashSet:
    """Hash set of non-negative integers using buckets + separate chaining."""

    __slots__ = ("_buckets", "_size")

    _INITIAL_CAPACITY = 769  # a prime, so ``key % capacity`` spreads keys well
    _MAX_LOAD_FACTOR = 0.75

    def __init__(self) -> None:
        """Create an empty set. O(m) for the initial bucket array."""
        self._buckets: list[list[int]] = [[] for _ in range(self._INITIAL_CAPACITY)]
        self._size = 0

    def _hash(self, key: int) -> int:
        """Map ``key`` to a bucket index. O(1)."""
        return key % len(self._buckets)

    def _bucket(self, key: int) -> list[int]:
        return self._buckets[self._hash(key)]

    def _resize(self) -> None:
        """Grow to ``2 * capacity + 1`` buckets and rehash every key. O(n + m)."""
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(2 * len(old_buckets) + 1)]
        for bucket in old_buckets:
            for key in bucket:
                self._bucket(key).append(key)

    def add(self, key: int) -> None:
        """Insert ``key`` if absent. Average O(1), amortised over resizes."""
        bucket = self._bucket(key)
        if key in bucket:  # membership test, NOT ``key is ...`` (see README)
            return
        bucket.append(key)
        self._size += 1
        if self._size > self._MAX_LOAD_FACTOR * len(self._buckets):
            self._resize()

    def remove(self, key: int) -> None:
        """Delete ``key`` if present. Average O(1)."""
        bucket = self._bucket(key)
        if key in bucket:
            # Swap-with-last then pop: O(1) removal, order inside a bucket
            # does not matter for a set.
            index = bucket.index(key)
            bucket[index] = bucket[-1]
            bucket.pop()
            self._size -= 1

    def contains(self, key: int) -> bool:
        """Return whether ``key`` is in the set. Average O(1)."""
        return key in self._bucket(key)

    def __len__(self) -> int:
        return self._size


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists."""
    if not operations or operations[0] != "MyHashSet":
        raise ValueError("the first operation must be the constructor")
    hash_set = MyHashSet(*arguments[0])
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(hash_set, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["MyHashSet", "add", "add", "contains", "contains", "add",
           "contains", "remove", "contains"]
    args = [[], [1], [2], [1], [3], [2], [2], [2], [2]]
    assert run(ops, args) == [None, None, None, True, False, None, True, None, False]

    # Colliding keys share a bucket and stay independent.
    s = MyHashSet()
    for k in (0, 769, 1538):
        s.add(k)
    s.remove(769)
    assert (s.contains(0), s.contains(769), s.contains(1538)) == (True, False, True)

    # Growth keeps every key reachable after rehashing.
    big = MyHashSet()
    for k in range(0, 1_000_001, 97):
        big.add(k)
    assert all(big.contains(k) for k in range(0, 1_000_001, 97))
    assert not big.contains(1) and len(big) == 1_000_000 // 97 + 1

    print("705 Design HashSet: all checks passed")
