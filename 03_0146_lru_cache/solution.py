"""LeetCode 146 — LRU Cache (Medium).

A fixed-capacity key/value cache. When it is full, inserting a new key
evicts the Least Recently Used one. Both ``get`` and ``put`` must run in
O(1) average time.

Design (composition):
    * ``dict[int, _Node]`` — finds a node by key in O(1).
    * doubly linked list of ``_Node`` — keeps recency order; moving or
      removing a node whose address we already have is O(1).
      ``head.next`` is the most recent entry, ``tail.prev`` the least recent.
    * two sentinel nodes (``head``, ``tail``) so insert/remove never has to
      special-case an empty list or the ends.

Complexity
----------
Time:  O(1) average for ``get`` and ``put``.
Space: O(capacity) — one dict entry and one node per cached key.
"""

from __future__ import annotations

from typing import Any


class _Node:
    """Doubly linked list node holding one cache entry."""

    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key          # kept so eviction can delete the dict entry
        self.value = value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """Least-Recently-Used cache built from a hash map and a linked list."""

    __slots__ = ("_capacity", "_map", "_head", "_tail")

    def __init__(self, capacity: int) -> None:
        """Create an empty cache holding at most ``capacity`` keys. O(1)."""
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._map: dict[int, _Node] = {}
        # Sentinels: real nodes always live strictly between head and tail.
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    # ----- linked-list primitives (all O(1)) -----------------------------
    def _remove(self, node: _Node) -> None:
        """Unlink ``node`` from the list."""
        node.prev.next = node.next  # type: ignore[union-attr]
        node.next.prev = node.prev  # type: ignore[union-attr]

    def _add_to_head(self, node: _Node) -> None:
        """Insert ``node`` right after the head sentinel (most recent)."""
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node  # type: ignore[union-attr]
        self._head.next = node

    def _move_to_head(self, node: _Node) -> None:
        """Mark ``node`` as most recently used."""
        self._remove(node)
        self._add_to_head(node)

    def _pop_tail(self) -> _Node:
        """Unlink and return the least recently used node."""
        node = self._tail.prev
        assert node is not None and node is not self._head, "list is empty"
        self._remove(node)
        return node

    # ----- public API ----------------------------------------------------
    def get(self, key: int) -> int:
        """Return the value for ``key`` (or -1) and mark it as recent. O(1)."""
        node = self._map.get(key)
        if node is None:
            return -1
        self._move_to_head(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        """Insert or update ``key``; evict the LRU key when over capacity. O(1)."""
        node = self._map.get(key)
        if node is not None:
            node.value = value
            self._move_to_head(node)
            return

        if len(self._map) == self._capacity:
            lru = self._pop_tail()
            del self._map[lru.key]

        node = _Node(key, value)
        self._map[key] = node
        self._add_to_head(node)

    def __len__(self) -> int:
        return len(self._map)


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists."""
    if not operations or operations[0] != "LRUCache":
        raise ValueError("the first operation must be the constructor")
    cache = LRUCache(*arguments[0])
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(cache, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    args = [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    assert run(ops, args) == [None, None, None, 1, None, -1, None, -1, 3, 4]

    # Updating an existing key refreshes its recency and does not evict.
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)          # 1 becomes most recent
    c.put(3, 3)           # evicts 2, not 1
    assert (c.get(1), c.get(2), c.get(3), len(c)) == (10, -1, 3, 2)

    # Capacity 1: every new key replaces the previous one.
    one = LRUCache(1)
    one.put(1, 1)
    one.put(2, 2)
    assert (one.get(1), one.get(2)) == (-1, 2)

    print("146 LRU Cache: all checks passed")
