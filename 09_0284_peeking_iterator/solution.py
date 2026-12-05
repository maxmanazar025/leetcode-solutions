"""LeetCode 284 — Peeking Iterator (Medium).

Given an iterator with ``next()`` and ``hasNext()``, add ``peek()``: return
the next element without advancing.

Approach: abstraction + wrapping.
``Iterator`` is an abstract interface. ``PeekingIterator`` depends only on
that interface (never on a list or an index), implements it itself and adds
``peek`` by buffering at most one element read ahead.

Complexity
----------
peek, next, hasNext: O(1) on top of the wrapped iterator.
Space:               O(1) — a one-element buffer.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class Iterator(ABC, Generic[T]):
    """Abstract forward-only iterator (the interface LeetCode provides)."""

    __slots__ = ()

    @abstractmethod
    def next(self) -> T:
        """Return the next element and advance."""

    @abstractmethod
    def hasNext(self) -> bool:  # noqa: N802 (LeetCode API name)
        """Return ``True`` if another element is available."""


class ListIterator(Iterator[T]):
    """Concrete iterator over a list."""

    __slots__ = ("_items", "_index")

    def __init__(self, items: list[T]) -> None:
        self._items = items
        self._index = 0

    def next(self) -> T:
        """Return the next element. Raises ``IndexError`` when exhausted."""
        item = self._items[self._index]
        self._index += 1
        return item

    def hasNext(self) -> bool:  # noqa: N802
        return self._index < len(self._items)


class PeekingIterator(Iterator[T]):
    """Adds ``peek`` to any ``Iterator`` without knowing its internals."""

    __slots__ = ("_source", "_buffer", "_has_buffer")

    def __init__(self, iterator: Iterator[T]) -> None:
        """Wrap ``iterator``. Nothing is consumed until needed. O(1)."""
        self._source = iterator
        self._buffer: T | None = None
        # A separate flag, so that any value (even None) can be buffered.
        self._has_buffer = False

    def peek(self) -> T:
        """Return the next element without advancing. O(1)."""
        if not self._has_buffer:
            self._buffer = self._source.next()
            self._has_buffer = True
        return self._buffer

    def next(self) -> T:
        """Return the next element and advance. O(1)."""
        if not self._has_buffer:
            return self._source.next()
        item = self._buffer
        self._buffer = None
        self._has_buffer = False
        return item

    def hasNext(self) -> bool:  # noqa: N802
        """Return ``True`` if a buffered or source element remains. O(1)."""
        return self._has_buffer or self._source.hasNext()


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor and receives the list to iterate;
    it returns nothing (``None``).
    """
    if not operations or operations[0] != "PeekingIterator":
        raise ValueError("the first operation must be the constructor")
    iterator = PeekingIterator(ListIterator(arguments[0][0]))
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(iterator, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["PeekingIterator", "next", "peek", "next", "next", "hasNext"]
    args = [[[1, 2, 3]], [], [], [], [], []]
    assert run(ops, args) == [None, 1, 2, 2, 3, False]

    # The abstract interface cannot be instantiated.
    try:
        Iterator()
    except TypeError:
        pass
    else:
        raise AssertionError("Iterator must be abstract")

    # None is a valid element, and peeking the last one keeps hasNext True.
    it = PeekingIterator(ListIterator([None]))
    assert it.peek() is None and it.hasNext()
    assert it.next() is None and not it.hasNext()

    # Wrappers compose, because PeekingIterator is itself an Iterator.
    nested = PeekingIterator(PeekingIterator(ListIterator([7, 8])))
    assert [nested.peek(), nested.next(), nested.next()] == [7, 7, 8]

    # Randomised cross-check against a plain index into the list.
    rng = random.Random(284)
    for _ in range(500):
        data = [rng.randint(1, 1000) for _ in range(rng.randint(1, 20))]
        it, i = PeekingIterator(ListIterator(data)), 0
        while i < len(data):
            assert it.hasNext()
            action = rng.choice(("peek", "next"))
            assert getattr(it, action)() == data[i]
            i += action == "next"
        assert not it.hasNext()

    print("284 Peeking Iterator: all checks passed")
