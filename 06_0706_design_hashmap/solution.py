"""LeetCode 706 — Design HashMap (Easy).

Implement a hash map without built-in hash table libraries:
``put(key, value)``, ``get(key)`` (``-1`` if absent) and ``remove(key)``.

Approach: separate chaining with a fixed number of buckets.
The key is hashed with ``key % size`` (a prime size, 1009, spreads keys
evenly). Each bucket is a small list of ``[key, value]`` pairs.

Complexity
----------
Time:  O(n / m) per operation, i.e. O(1) on average (n entries, m buckets);
       O(n) worst case if every key collides into one bucket.
Space: O(n + m)
"""

from __future__ import annotations

from typing import Any


class MyHashMap:
    """Hash map using separate chaining over a fixed prime bucket count."""

    __slots__ = ("_size", "_buckets")

    def __init__(self) -> None:
        """Create an empty map with 1009 buckets. O(m)."""
        self._size: int = 1009  # prime -> even spread of keys
        self._buckets: list[list[list[int]]] = [[] for _ in range(self._size)]

    def _bucket(self, key: int) -> list[list[int]]:
        """Return the chain that ``key`` belongs to. O(1)."""
        return self._buckets[key % self._size]

    def put(self, key: int, value: int) -> None:
        """Insert ``key -> value`` or overwrite an existing key. O(1) avg."""
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        """Return the value for ``key``, or ``-1`` if absent. O(1) avg."""
        for pair in self._bucket(key):
            if pair[0] == key:
                return pair[1]
        return -1

    def remove(self, key: int) -> None:
        """Delete ``key`` if present; do nothing otherwise. O(1) avg."""
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "MyHashMap":
        raise ValueError("the first operation must be the constructor")
    hash_map = MyHashMap()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(hash_map, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["MyHashMap", "put", "put", "get", "get", "put", "get", "remove", "get"]
    args = [[], [1, 1], [2, 2], [1], [3], [2, 1], [2], [2], [2]]
    assert run(ops, args) == [None, None, None, 1, -1, None, 1, None, -1]

    # Edge cases: missing key, removing a missing key, key 0 and max key.
    m = MyHashMap()
    assert m.get(0) == -1
    m.remove(5)  # must not raise
    m.put(0, 7)
    m.put(10**6, 9)
    assert (m.get(0), m.get(10**6)) == (7, 9)

    # Colliding keys (same bucket) must stay independent.
    a, b = 1, 1 + 1009
    m.put(a, 10)
    m.put(b, 20)
    assert (m.get(a), m.get(b)) == (10, 20)
    m.remove(a)
    assert (m.get(a), m.get(b)) == (-1, 20)

    # Overwrite keeps a single entry.
    m.put(b, 30)
    assert m.get(b) == 30

    print("706 Design HashMap: all checks passed")
