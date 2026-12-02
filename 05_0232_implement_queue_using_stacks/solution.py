"""LeetCode 232 — Implement Queue using Stacks (Easy).

Implement a FIFO queue (``push``, ``pop``, ``peek``, ``empty``) using only
standard stack operations (push to top, pop from top, peek at top, size,
is-empty).

Approach: two stacks.
``_first_in`` receives every pushed element. ``_first_out`` holds elements in
reversed order, so its top is the front of the queue. Elements are moved
from ``_first_in`` to ``_first_out`` only when ``_first_out`` is empty;
each element is moved at most once, which gives amortised O(1).

Complexity
----------
push:  O(1)
pop:   O(1) amortised (O(n) worst case for a single call that moves elements)
peek:  O(1) amortised
empty: O(1)
Space: O(n)
"""

from __future__ import annotations

from typing import Any


class MyQueue:
    """FIFO queue built from two LIFO stacks (plain Python lists)."""

    __slots__ = ("_first_in", "_first_out")

    def __init__(self) -> None:
        """Create an empty queue. O(1)."""
        self._first_in: list[int] = []   # input stack: new elements land here
        self._first_out: list[int] = []  # output stack: top == queue front

    def _move_if_needed(self) -> None:
        """Refill the output stack, but only when it is empty.

        Moving only on an empty output stack preserves FIFO order and means
        every element is moved at most once -> amortised O(1).
        """
        if not self._first_out:
            while self._first_in:
                self._first_out.append(self._first_in.pop())

    def push(self, x: int) -> None:
        """Add ``x`` to the back of the queue. O(1)."""
        self._first_in.append(x)

    def pop(self) -> int:
        """Remove and return the front element. O(1) amortised."""
        self._move_if_needed()
        return self._first_out.pop()

    def peek(self) -> int:
        """Return the front element without removing it. O(1) amortised."""
        self._move_if_needed()
        return self._first_out[-1]

    def empty(self) -> bool:
        """Return ``True`` if the queue has no elements. O(1)."""
        return not self._first_in and not self._first_out


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "MyQueue":
        raise ValueError("the first operation must be the constructor")
    queue = MyQueue()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(queue, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["MyQueue", "push", "push", "peek", "pop", "empty"]
    args = [[], [1], [2], [], [], []]
    assert run(ops, args) == [None, None, None, 1, 1, False]

    # Edge case: a new queue is empty.
    assert MyQueue().empty() is True

    # Interleaving push/pop must keep FIFO order across the two stacks.
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.pop() == 1
    q.push(3)           # lands in _first_in while _first_out still holds 2
    assert q.peek() == 2
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.empty() is True

    print("232 Implement Queue using Stacks: all checks passed")
