"""LeetCode 1603 — Design Parking System (Easy).

A parking lot has three kinds of slots: big, medium and small, each with a
fixed capacity. ``addCar(carType)`` parks a car of type 1 (big), 2 (medium)
or 3 (small) if a slot of that size is free.

Complexity
----------
Time:  O(1) for ``__init__`` and ``addCar``.
Space: O(1) — three counters, independent of the number of calls.
"""

from __future__ import annotations

from typing import Any


class ParkingSystem:
    """Fixed-capacity parking lot with one free-slot counter per car type.

    The counters live in a list indexed directly by ``carType``
    (index 0 is unused), so ``addCar`` is a single lookup instead of an
    ``if/elif`` chain, and adding a new car size means adding one element.
    """

    __slots__ = ("_slots",)

    BIG, MEDIUM, SMALL = 1, 2, 3

    def __init__(self, big: int, medium: int, small: int) -> None:
        """Create the lot with the given number of slots per size. O(1)."""
        if min(big, medium, small) < 0:
            raise ValueError("slot counts must be non-negative")
        # Index 0 is a placeholder so that carType maps 1:1 to an index.
        self._slots: list[int] = [0, big, medium, small]

    def addCar(self, carType: int) -> bool:  # noqa: N802 (LeetCode API name)
        """Park a car of ``carType`` if a matching slot is free. O(1).

        Returns:
            ``True`` if the car was parked, ``False`` if that size is full.

        Raises:
            ValueError: if ``carType`` is not 1, 2 or 3.
        """
        if not self.BIG <= carType <= self.SMALL:
            raise ValueError(f"unknown carType: {carType}")
        if self._slots[carType] == 0:
            return False
        self._slots[carType] -= 1
        return True


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "ParkingSystem":
        raise ValueError("the first operation must be the constructor")
    system = ParkingSystem(*arguments[0])
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(system, name)(*args))
    return output


if __name__ == "__main__":
    # Example 1 from the problem statement.
    ops = ["ParkingSystem", "addCar", "addCar", "addCar", "addCar"]
    args = [[1, 1, 0], [1], [2], [3], [1]]
    assert run(ops, args) == [None, True, True, False, False]

    # Edge case: zero capacity everywhere.
    empty = ParkingSystem(0, 0, 0)
    assert [empty.addCar(t) for t in (1, 2, 3)] == [False, False, False]

    # Slots are consumed one by one and never go negative.
    lot = ParkingSystem(2, 0, 1)
    assert [lot.addCar(1), lot.addCar(1), lot.addCar(1)] == [True, True, False]

    print("1603 Design Parking System: all checks passed")
