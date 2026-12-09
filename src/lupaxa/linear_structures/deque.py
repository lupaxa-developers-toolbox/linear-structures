"""A double-ended queue."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from lupaxa.linear_structures.exceptions import EmptyStructureError

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("next", "prev", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.prev: _Node[T] | None = None
        self.next: _Node[T] | None = None


class LinkedDeque(Generic[T]):
    """A deque. Values can enter and leave at either end."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.push_back(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def push_front(self, value: T) -> None:
        """Add ``value`` at the front."""
        node = _Node(value)
        node.next = self._head
        if self._head is None:
            self._tail = node
        else:
            self._head.prev = node
        self._head = node
        self._size += 1

    def push_back(self, value: T) -> None:
        """Add ``value`` at the back."""
        node = _Node(value)
        node.prev = self._tail
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def pop_front(self) -> T:
        """Remove and return the front value."""
        if self._head is None:
            raise EmptyStructureError("The deque is empty.")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        else:
            self._head.prev = None
        self._size -= 1
        return value

    def pop_back(self) -> T:
        """Remove and return the back value."""
        if self._tail is None:
            raise EmptyStructureError("The deque is empty.")
        value = self._tail.value
        self._tail = self._tail.prev
        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None
        self._size -= 1
        return value

    def peek_front(self) -> T:
        """Return the front value."""
        if self._head is None:
            raise EmptyStructureError("The deque is empty.")
        return self._head.value

    def peek_back(self) -> T:
        """Return the back value."""
        if self._tail is None:
            raise EmptyStructureError("The deque is empty.")
        return self._tail.value

    def visualize(self) -> str:
        """Return the deque from front to back."""
        if self._size == 0:
            return "empty"
        body = " <-> ".join(f"[{value}]" for value in self)
        return f"front {body} back"
