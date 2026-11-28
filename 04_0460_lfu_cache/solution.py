"""LeetCode 460 — LFU Cache (Hard).

A fixed-capacity key/value cache. When it is full, inserting a new key
evicts the Least Frequently Used key; among keys with the same frequency
the Least Recently Used one goes first. ``get`` and ``put`` must be O(1).

Architecture:
    * ``key_to_node: dict[int, _Node]`` — O(1) lookup of an entry
      (each node stores key, value and its use count ``freq``).
    * ``freq_to_list: dict[int, _DoublyLinkedList]`` — one recency list per
      frequency. New/used nodes go to the front; the back is the LRU node
      of that frequency.
    * ``min_freq: int`` — the smallest frequency currently present, so the
      eviction victim is always ``freq_to_list[min_freq].pop_last()``.

Complexity
----------
Time:  O(1) average for ``get`` and ``put``.
Space: O(capacity) — one node per key plus at most ``capacity`` lists.
"""

from __future__ import annotations

from typing import Any


class _Node:
    """One cache entry and its position in a frequency list."""

    __slots__ = ("key", "value", "freq", "prev", "next")

    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.freq = 1
        self.prev: _Node | None = None
        self.next: _Node | None = None


class _DoublyLinkedList:
    """Recency-ordered list with sentinels: front = most recent, back = LRU."""

    __slots__ = ("_head", "_tail", "size")

    def __init__(self) -> None:
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head
        self.size = 0

    def append_front(self, node: _Node) -> None:
        """Insert ``node`` as the most recently used entry. O(1)."""
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node  # type: ignore[union-attr]
        self._head.next = node
        self.size += 1

    def remove(self, node: _Node) -> None:
        """Unlink ``node`` (which must belong to this list). O(1)."""
        node.prev.next = node.next  # type: ignore[union-attr]
        node.next.prev = node.prev  # type: ignore[union-attr]
        node.prev = node.next = None
        self.size -= 1

    def pop_last(self) -> _Node:
        """Unlink and return the least recently used node. O(1)."""
        node = self._tail.prev
        assert node is not None and node is not self._head, "list is empty"
        self.remove(node)
        return node


class LFUCache:
    """Least-Frequently-Used cache with LRU tie-breaking, O(1) per call."""

    __slots__ = ("_capacity", "_key_to_node", "_freq_to_list", "_min_freq")

    def __init__(self, capacity: int) -> None:
        """Create an empty cache. ``capacity == 0`` is valid: it stores nothing."""
        if capacity < 0:
            raise ValueError("capacity must be non-negative")
        self._capacity = capacity
        self._key_to_node: dict[int, _Node] = {}
        self._freq_to_list: dict[int, _DoublyLinkedList] = {}
        self._min_freq = 0

    def _list_for(self, freq: int) -> _DoublyLinkedList:
        bucket = self._freq_to_list.get(freq)
        if bucket is None:
            bucket = self._freq_to_list[freq] = _DoublyLinkedList()
        return bucket

    def _touch(self, node: _Node) -> None:
        """Record one more use of ``node``: move it from freq f to f + 1. O(1)."""
        old_list = self._freq_to_list[node.freq]
        old_list.remove(node)
        if old_list.size == 0:
            del self._freq_to_list[node.freq]
            # Only this node had the minimum frequency, and it now has f + 1.
            if self._min_freq == node.freq:
                self._min_freq += 1
        node.freq += 1
        self._list_for(node.freq).append_front(node)

    def get(self, key: int) -> int:
        """Return the value for ``key`` (or -1) and count the use. O(1)."""
        node = self._key_to_node.get(key)
        if node is None:
            return -1
        self._touch(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        """Insert or update ``key``; evict the LFU (then LRU) key if full. O(1)."""
        if self._capacity == 0:
            return

        node = self._key_to_node.get(key)
        if node is not None:
            node.value = value
            self._touch(node)
            return

        if len(self._key_to_node) == self._capacity:
            victim_list = self._freq_to_list[self._min_freq]
            victim = victim_list.pop_last()
            if victim_list.size == 0:
                del self._freq_to_list[self._min_freq]
            del self._key_to_node[victim.key]

        node = _Node(key, value)
        self._key_to_node[key] = node
        self._list_for(1).append_front(node)
        self._min_freq = 1  # a brand-new key always has the lowest frequency

    def __len__(self) -> int:
        return len(self._key_to_node)


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists."""
    if not operations or operations[0] != "LFUCache":
        raise ValueError("the first operation must be the constructor")
    cache = LFUCache(*arguments[0])
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(cache, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["LFUCache", "put", "put", "get", "put", "get", "get", "put",
           "get", "get", "get"]
    args = [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
    assert run(ops, args) == [None, None, None, 1, None, -1, 3, None, -1, 3, 4]

    # capacity == 0: nothing is ever stored.
    zero = LFUCache(0)
    zero.put(1, 1)
    assert (zero.get(1), len(zero)) == (-1, 0)

    # Frequency tie -> the least recently used key is evicted.
    c = LFUCache(2)
    c.put(1, 1)
    c.put(2, 2)          # both freq 1; key 1 is older
    c.put(3, 3)          # evicts 1
    assert (c.get(1), c.get(2), c.get(3)) == (-1, 2, 3)

    # Updating a value counts as a use.
    u = LFUCache(2)
    u.put(1, 1)
    u.put(2, 2)
    u.put(1, 10)         # key 1 -> freq 2
    u.put(3, 3)          # evicts key 2 (freq 1)
    assert (u.get(1), u.get(2), u.get(3)) == (10, -1, 3)

    print("460 LFU Cache: all checks passed")
