"""LeetCode 933 — Number of Recent Calls (Easy).

``RecentCounter.ping(t)`` records a request at time ``t`` (milliseconds) and
returns how many requests happened in the inclusive window ``[t - 3000, t]``.
Every call uses a strictly larger ``t`` than the previous one.

Approach: a sliding window kept in a FIFO queue.
Because ``t`` only grows, the oldest timestamps are always at the front.
On each ping, append ``t`` and pop from the front every timestamp that is
older than ``t - 3000``. What remains is exactly the window, so the answer
is the queue's length.

Complexity
----------
ping:  O(1) amortized — each timestamp is appended once and popped at most once.
Space: O(W) — W is the number of pings inside one 3000 ms window
       (at most 3001, because timestamps are strictly increasing integers).
"""

from __future__ import annotations

from collections import deque
from typing import Any


class RecentCounter:
    """Counts requests in the last ``WINDOW_MS`` milliseconds (inclusive)."""

    __slots__ = ("_window",)

    WINDOW_MS = 3000

    def __init__(self) -> None:
        """Create a counter with no recorded requests. O(1)."""
        self._window: deque[int] = deque()

    def ping(self, t: int) -> int:
        """Record a request at time ``t``; return requests in ``[t - 3000, t]``.

        Amortized O(1): every timestamp leaves the queue at most once.

        Raises:
            ValueError: if ``t`` is not larger than the previous ping.
        """
        if self._window and t <= self._window[-1]:
            raise ValueError("ping times must be strictly increasing")
        self._window.append(t)
        oldest_allowed = t - self.WINDOW_MS
        while self._window[0] < oldest_allowed:
            self._window.popleft()
        return len(self._window)


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "RecentCounter":
        raise ValueError("the first operation must be the constructor")
    counter = RecentCounter()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(counter, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["RecentCounter", "ping", "ping", "ping", "ping"]
    args = [[], [1], [100], [3001], [3002]]
    assert run(ops, args) == [None, 1, 2, 3, 3]

    # Window bounds are inclusive: t - 3000 still counts, t - 3001 does not.
    c = RecentCounter()
    assert (c.ping(1000), c.ping(4000), c.ping(4001)) == (1, 2, 2)

    # Large gaps empty the window completely.
    c = RecentCounter()
    assert (c.ping(1), c.ping(2), c.ping(10_000)) == (1, 2, 1)

    # Non-increasing times are rejected instead of silently miscounting.
    try:
        c.ping(10_000)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")

    # Randomised cross-check against a brute-force count.
    rng = random.Random(933)
    for _ in range(300):
        c, seen, t = RecentCounter(), [], 0
        for _ in range(rng.randint(1, 80)):
            t += rng.choice((1, 2, 50, 999, 1500, 3000, 3001, 5000))
            seen.append(t)
            expected = sum(1 for x in seen if t - 3000 <= x <= t)
            assert c.ping(t) == expected

    print("933 Number of Recent Calls: all checks passed")
