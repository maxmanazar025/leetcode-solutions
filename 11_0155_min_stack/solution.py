"""LeetCode 155 — Min Stack (Medium).

A stack supporting ``push``, ``pop``, ``top`` and ``getMin`` (the minimum
element), each in constant time.

Approach: store the running minimum next to every element.
Each stack entry is ``(value, minimum_of_stack_up_to_and_including_value)``.
Popping an entry also discards the minimum that belonged to it, so the
minimum is always correct for the elements that remain.

Complexity
----------
push, pop, top, getMin: O(1)
Space:                  O(n) — one extra integer per element.
"""

from __future__ import annotations

from typing import Any


class MinStack:
    """Stack that reports its minimum in O(1)."""

    __slots__ = ("_stack",)

    def __init__(self) -> None:
        """Create an empty stack. O(1)."""
        self._stack: list[tuple[int, int]] = []  # (value, min so far)

    def push(self, val: int) -> None:
        """Push ``val``. O(1)."""
        current_min = min(val, self._stack[-1][1]) if self._stack else val
        self._stack.append((val, current_min))

    def pop(self) -> None:
        """Remove the top element. O(1).

        Raises:
            IndexError: if the stack is empty.
        """
        self._stack.pop()

    def top(self) -> int:
        """Return the top element. O(1)."""
        return self._stack[-1][0]

    def getMin(self) -> int:  # noqa: N802 (LeetCode API name)
        """Return the minimum element of the stack. O(1)."""
        return self._stack[-1][1]


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "MinStack":
        raise ValueError("the first operation must be the constructor")
    stack = MinStack()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(stack, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
    args = [[], [-2], [0], [-3], [], [], [], []]
    assert run(ops, args) == [None, None, None, None, -3, None, 0, -2]

    # Edge cases: duplicates of the minimum and extreme values.
    s = MinStack()
    for v in (2, 2, -(2**31)):
        s.push(v)
    assert s.getMin() == -(2**31)
    s.pop()
    assert s.getMin() == 2
    s.pop()
    assert (s.getMin(), s.top()) == (2, 2)  # the duplicate min must survive

    # Randomised cross-check against min() over a plain list.
    rng = random.Random(155)
    for _ in range(500):
        s, ref = MinStack(), []
        for _ in range(rng.randint(1, 60)):
            if ref and rng.random() < 0.4:
                s.pop()
                ref.pop()
            else:
                v = rng.randint(-20, 20)
                s.push(v)
                ref.append(v)
            if ref:
                assert s.top() == ref[-1]
                assert s.getMin() == min(ref)

    print("155 Min Stack: all checks passed")
