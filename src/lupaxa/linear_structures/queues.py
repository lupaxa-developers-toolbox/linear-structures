"""Linked, circular, and priority queues."""

from __future__ import annotations

import heapq
from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from lupaxa.linear_structures.exceptions import EmptyStructureError, StructureFullError

T = TypeVar("T")


def _priority_text(priority: float) -> str:
    if float(priority).is_integer():
        return str(int(priority))
    return str(priority)


class _Node(Generic[T]):
    __slots__ = ("next", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class LinkedQueue(Generic[T]):
    """A first-in, first-out queue."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.enqueue(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def enqueue(self, value: T) -> None:
        """Add ``value`` at the back."""
        node = _Node(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front value."""
        if self._head is None:
            raise EmptyStructureError("The queue is empty.")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value

    def peek(self) -> T:
        """Return the front value."""
        if self._head is None:
            raise EmptyStructureError("The queue is empty.")
        return self._head.value

    def visualize(self) -> str:
        """Return the queue from front to back."""
        if self._size == 0:
            return "empty"
        body = " -> ".join(f"[{value}]" for value in self)
        return f"front {body} back"


class CircularQueue(Generic[T]):
    """A first-in, first-out queue with a fixed number of slots."""

    def __init__(self, capacity: int, values: Iterable[T] | None = None) -> None:
        if capacity < 1:
            raise ValueError("Capacity must be at least 1.")
        self.capacity = capacity
        self._slots: list[T | None] = [None] * capacity
        self._head = 0
        self._size = 0
        if values is not None:
            for value in values:
                self.enqueue(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        for offset in range(self._size):
            value = self._slots[(self._head + offset) % self.capacity]
            assert value is not None
            yield value

    def is_full(self) -> bool:
        """Return whether every slot is in use."""
        return self._size == self.capacity

    def enqueue(self, value: T) -> None:
        """Add ``value`` at the back."""
        if self.is_full():
            raise StructureFullError("The queue is full.")
        slot = (self._head + self._size) % self.capacity
        self._slots[slot] = value
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front value."""
        if self._size == 0:
            raise EmptyStructureError("The queue is empty.")
        value = self._slots[self._head]
        assert value is not None
        self._slots[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._size -= 1
        return value

    def peek(self) -> T:
        """Return the front value."""
        if self._size == 0:
            raise EmptyStructureError("The queue is empty.")
        value = self._slots[self._head]
        assert value is not None
        return value

    def visualize(self) -> str:
        """Return the occupied slots from front to back."""
        if self._size == 0:
            return "empty"
        body = " -> ".join(f"[{value}]" for value in self)
        return f"front {body} back"


class PriorityQueue(Generic[T]):
    """A queue that returns the lowest priority first.

    Equal priorities leave in the order they were enqueued.
    """

    def __init__(self, items: Iterable[tuple[T, float]] | None = None) -> None:
        self._heap: list[tuple[float, int, T]] = []
        self._sequence = 0
        if items is not None:
            for value, priority in items:
                self.enqueue(value, priority=priority)

    def __len__(self) -> int:
        return len(self._heap)

    def __iter__(self) -> Iterator[T]:
        for _priority, _sequence, value in sorted(self._heap):
            yield value

    def enqueue(self, value: T, *, priority: float) -> None:
        """Add ``value`` with ``priority``. A smaller number leaves first."""
        heapq.heappush(self._heap, (priority, self._sequence, value))
        self._sequence += 1

    def dequeue(self) -> T:
        """Remove and return the value with the lowest priority."""
        if not self._heap:
            raise EmptyStructureError("The queue is empty.")
        return heapq.heappop(self._heap)[2]

    def peek(self) -> T:
        """Return the value with the lowest priority."""
        if not self._heap:
            raise EmptyStructureError("The queue is empty.")
        return self._heap[0][2]

    def peek_priority(self) -> float:
        """Return the priority of the next value."""
        if not self._heap:
            raise EmptyStructureError("The queue is empty.")
        return self._heap[0][0]

    def visualize(self) -> str:
        """Return the queue in leave order, with each priority beside its value."""
        if not self._heap:
            return "empty"
        rows = ["next"]
        for priority, _sequence, value in sorted(self._heap):
            rows.append(f"[{value}] ({_priority_text(priority)})")
        return "\n".join(rows)
