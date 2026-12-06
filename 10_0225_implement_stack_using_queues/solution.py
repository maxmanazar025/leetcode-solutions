"""LeetCode 225 — Implement Stack using Queues (Easy).

Implement a LIFO stack (``push``, ``pop``, ``top``, ``empty``) using only
standard queue operations (push to back, pop from front, peek front, size,
is-empty). Here a ``deque`` is used strictly through ``append``,
``popleft``, ``[0]`` and ``len``.

Approach: one queue, rotate on push.
After appending the new element to the back, rotate the ``n`` older elements
behind it (pop from the front, append to the back). The newest element is
then at the front, so the queue's front is always the stack's top.

Complexity
----------
push:  O(n)
pop:   O(1)
top:   O(1)
empty: O(1)
Space: O(n)
"""

from __future__ import annotations

from collections import deque
from typing import Any


class MyStack:
    """LIFO stack built on a single FIFO queue."""

    __slots__ = ("_queue",)

    def __init__(self) -> None:
        """Create an empty stack. O(1)."""
        self._queue: deque[int] = deque()

    def push(self, x: int) -> None:
        """Push ``x`` on top. O(n): rotate older elements behind ``x``."""
        self._queue.append(x)
        for _ in range(len(self._queue) - 1):
            self._queue.append(self._queue.popleft())

    def pop(self) -> int:
        """Remove and return the top element. O(1)."""
        return self._queue.popleft()

    def top(self) -> int:
        """Return the top element without removing it. O(1)."""
        return self._queue[0]

    def empty(self) -> bool:
        """Return ``True`` if the stack has no elements. O(1)."""
        return not self._queue


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "MyStack":
        raise ValueError("the first operation must be the constructor")
    stack = MyStack()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(stack, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["MyStack", "push", "push", "top", "pop", "empty"]
    args = [[], [1], [2], [], [], []]
    assert run(ops, args) == [None, None, None, 2, 2, False]

    # Edge case: a new stack is empty; one push/pop returns it to empty.
    s = MyStack()
    assert s.empty() is True
    s.push(9)
    assert (s.top(), s.pop(), s.empty()) == (9, 9, True)

    # Randomised cross-check against a plain list used as a stack.
    rng = random.Random(225)
    for _ in range(500):
        s, ref = MyStack(), []
        for _ in range(rng.randint(1, 60)):
            if ref and rng.random() < 0.4:
                if rng.random() < 0.5:
                    assert s.top() == ref[-1]
                else:
                    assert s.pop() == ref.pop()
            else:
                v = rng.randint(1, 9)
                s.push(v)
                ref.append(v)
            assert s.empty() == (not ref)

    print("225 Implement Stack using Queues: all checks passed")
