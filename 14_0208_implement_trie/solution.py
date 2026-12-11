"""LeetCode 208 — Implement Trie (Prefix Tree) (Medium).

A trie stores strings character by character in a tree, so words that share
a prefix share the path for that prefix. Operations:

* ``insert(word)``      — add a word;
* ``search(word)``      — is this exact word stored?
* ``startsWith(prefix)``— does any stored word start with this prefix?

Approach: composition of ``_TrieNode`` objects. Each node maps a character to
a child node and has an ``is_end`` flag marking that a whole word ends there.
``search`` and ``startsWith`` share one walk (``_find``); they differ only in
whether the last node must be the end of a word.

Complexity (L = length of the word or prefix)
----------
insert:     O(L)
search:     O(L)
startsWith: O(L)
Space:      O(total characters inserted) in the worst case (no shared prefixes).
"""

from __future__ import annotations

from typing import Any


class _TrieNode:
    """One trie node: outgoing edges by character, plus an end-of-word flag."""

    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end = False


class Trie:
    """Prefix tree for lowercase words, built from ``_TrieNode`` objects."""

    __slots__ = ("_root",)

    def __init__(self) -> None:
        """Create an empty trie. O(1). The root stands for the empty prefix."""
        self._root = _TrieNode()

    def insert(self, word: str) -> None:
        """Add ``word``, creating only the nodes that do not exist yet. O(L)."""
        node = self._root
        for ch in word:
            child = node.children.get(ch)
            if child is None:
                child = node.children[ch] = _TrieNode()
            node = child
        node.is_end = True

    def _find(self, text: str) -> _TrieNode | None:
        """Walk the path for ``text``; return its last node, or None if missing. O(L)."""
        node = self._root
        for ch in text:
            child = node.children.get(ch)
            if child is None:
                return None
            node = child
        return node

    def search(self, word: str) -> bool:
        """Return whether exactly ``word`` was inserted. O(L)."""
        node = self._find(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:  # noqa: N802 (LeetCode API name)
        """Return whether some inserted word starts with ``prefix``. O(L)."""
        return self._find(prefix) is not None


def run(operations: list[str], arguments: list[list[Any]]) -> list[Any]:
    """Replay LeetCode's parallel ``operations`` / ``arguments`` lists.

    The first operation is the constructor; it returns nothing, which
    LeetCode prints as ``null`` (``None`` in Python).
    """
    if not operations or operations[0] != "Trie":
        raise ValueError("the first operation must be the constructor")
    trie = Trie()
    output: list[Any] = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        output.append(getattr(trie, name)(*args))
    return output


if __name__ == "__main__":
    import random

    # Example 1 from the problem statement.
    ops = ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
    args = [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
    assert run(ops, args) == [None, None, True, False, True, None, True]

    # A prefix of a stored word is not a stored word; a longer word is neither.
    t = Trie()
    t.insert("car")
    assert (t.search("ca"), t.search("cart"), t.startsWith("cart")) == (False, False, False)
    assert (t.startsWith("c"), t.startsWith("car")) == (True, True)

    # Inserting twice changes nothing; the empty prefix is the root, so it always matches.
    t.insert("car")
    assert t.search("car") and t.startsWith("")

    # Randomised cross-check against a set of words.
    rng = random.Random(208)
    alphabet = "abc"
    for _ in range(300):
        t, words = Trie(), set()
        for _ in range(rng.randint(1, 40)):
            w = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 5)))
            op = rng.random()
            if op < 0.4:
                t.insert(w)
                words.add(w)
            elif op < 0.7:
                assert t.search(w) == (w in words)
            else:
                assert t.startsWith(w) == any(x.startswith(w) for x in words)

    print("208 Implement Trie: all checks passed")
