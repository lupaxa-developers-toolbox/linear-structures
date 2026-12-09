"""Array-backed and linked stacks."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from lupaxa.linear_structures.exceptions import EmptyStructureError

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("next", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class ArrayStack(Generic[T]):
    """A stack stored in a dynamic array. The last pushed value is the top."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._items: list[T] = [] if values is None else list(values)

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def push(self, value: T) -> None:
        """Put ``value`` on top."""
        self._items.append(value)

    def pop(self) -> T:
        """Remove and return the top value."""
        if not self._items:
            raise EmptyStructureError("The stack is empty.")
        return self._items.pop()

    def peek(self) -> T:
        """Return the top value."""
        if not self._items:
            raise EmptyStructureError("The stack is empty.")
        return self._items[-1]

    def visualize(self) -> str:
        """Return the stack with the top line first."""
        if not self._items:
            return "empty"
        rows = ["top", *[f"[{value}]" for value in reversed(self._items)], "bottom"]
        return "\n".join(rows)


class LinkedStack(Generic[T]):
    """A stack stored as linked nodes. The last pushed value is the top."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.push(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        values: list[T] = []
        node = self._head
        while node is not None:
            values.append(node.value)
            node = node.next
        return iter(reversed(values))

    def push(self, value: T) -> None:
        """Put ``value`` on top."""
        node = _Node(value)
        node.next = self._head
        self._head = node
        self._size += 1

    def pop(self) -> T:
        """Remove and return the top value."""
        if self._head is None:
            raise EmptyStructureError("The stack is empty.")
        value = self._head.value
        self._head = self._head.next
        self._size -= 1
        return value

    def peek(self) -> T:
        """Return the top value."""
        if self._head is None:
            raise EmptyStructureError("The stack is empty.")
        return self._head.value

    def visualize(self) -> str:
        """Return the stack with the top line first."""
        if self._head is None:
            return "empty"
        rows = ["top"]
        node: _Node[T] | None = self._head
        while node is not None:
            rows.append(f"[{node.value}]")
            node = node.next
        rows.append("bottom")
        return "\n".join(rows)
