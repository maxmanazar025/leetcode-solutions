"""LeetCode 895 — Maximum Frequency Stack (Hard).

A stack whose ``pop`` removes the most frequent element; ties are broken by
removing the one pushed most recently.

Approach: one stack per frequency.
``_freq[v]`` is the current count of ``v``. ``_groups[f]`` is a stack of the
values that reached count ``f``, in push order. ``_max_freq`` is the highest
non-empty group. A value with count 3 sits in groups 1, 2 and 3, so popping
it from group 3 leaves its older positions intact.

Complexity
----------
push, pop: O(1)
Space:     O(n)
"""

from __future__ import annotations

from typing import Any


class FreqStack:
    """Stack that pops the most frequent (then most recent) value."""

    __slots__ = ("_freq", "_groups", "_max_freq")

    def __init__(self) -> None:
        """Create an empty frequency stack. O(1)."""
        self._freq: dict[int, int] = {}
        self._groups: dict[int, list[int]] = {}
        self._max_freq: int = 0

    def push(self, val: int) -> None:
        """Push ``val``. O(1)."""
        f = self._freq.get(val, 0) + 1
        self._freq[val] = f
        self._groups.setdefault(f, []).append(val)
        if f > self._max_freq:
            self._max_freq = f

    def pop(self) -> int:
        """Remove and return the most frequent, most recent value. O(1).

        Raises:
            KeyError: if the stack is empty.
        """
        group = self._groups[self._max_freq]
        val = group.pop()
        if self._freq[val] == 1:
            del self._freq[val]
        else:
            self._freq[val] -= 1
        if not group:
            del self._groups[self._max_freq]
            # Group max_freq - 1 is non-empty whenever elements remain.
            self._max_freq -= 1
        return val


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "FreqStack":
        raise ValueError("the first operation must be the constructor")
    stack = FreqStack()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(stack, name)(*args))
    return output


def _brute_pop(items: list[int]) -> int:
    """O(n^2) reference: scan from the top for a most frequent value."""
    best = max(items.count(v) for v in items)
    for i in range(len(items) - 1, -1, -1):
        if items.count(items[i]) == best:
            return items.pop(i)
    raise AssertionError("unreachable")


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["FreqStack"] + ["push"] * 6 + ["pop"] * 4
    args = [[], [5], [7], [5], [7], [4], [5], [], [], [], []]
    assert run(ops, args) == [None] * 7 + [5, 7, 5, 4]

    # Edge case: the stack can be emptied and reused.
    s = FreqStack()
    s.push(0)
    assert s.pop() == 0
    s.push(1)
    s.push(2)
    assert [s.pop(), s.pop()] == [2, 1]

    # Randomised cross-check against the brute-force reference.
    rng = random.Random(895)
    for _ in range(500):
        s, items = FreqStack(), []
        for _ in range(rng.randint(1, 60)):
            if items and rng.random() < 0.4:
                assert s.pop() == _brute_pop(items)
            else:
                v = rng.randint(0, 6)
                s.push(v)
                items.append(v)
        while items:
            assert s.pop() == _brute_pop(items)

    print("895 Maximum Frequency Stack: all checks passed")
