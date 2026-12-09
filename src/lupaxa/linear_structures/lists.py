"""Singly linked, doubly linked, and circular lists."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from lupaxa.linear_structures.exceptions import EmptyStructureError, IndexOutOfRangeError

T = TypeVar("T")


def _resolve_index(index: int, size: int) -> int:
    """Return ``index`` as a position in ``0 .. size - 1``."""
    if size == 0:
        raise EmptyStructureError("The list is empty.")
    original = index
    if index < 0:
        index += size
    if index < 0 or index >= size:
        raise IndexOutOfRangeError(f"Index {original} is outside the list.")
    return index


def _resolve_insert_index(index: int, size: int) -> int:
    """Return where ``list.insert`` would place a value."""
    if index < 0:
        index += size
    if index < 0:
        return 0
    if index > size:
        return size
    return index


class _Node(Generic[T]):
    __slots__ = ("next", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class _DoubleNode(Generic[T]):
    __slots__ = ("next", "prev", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.prev: _DoubleNode[T] | None = None
        self.next: _DoubleNode[T] | None = None


class SinglyLinkedList(Generic[T]):
    """A list whose nodes point only toward the tail."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __getitem__(self, index: int) -> T:
        return self.get(index)

    def append(self, value: T) -> None:
        """Add ``value`` at the tail."""
        node = _Node(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Add ``value`` at the head."""
        node = _Node(value)
        node.next = self._head
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert ``value`` at ``index``. An index past the end appends."""
        index = _resolve_insert_index(index, self._size)
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        previous = self._node_at(index - 1)
        node = _Node(value)
        node.next = previous.next
        previous.next = node
        self._size += 1

    def get(self, index: int) -> T:
        """Return the value at ``index``."""
        return self._node_at(_resolve_index(index, self._size)).value

    def pop(self, index: int = -1) -> T:
        """Remove and return the value at ``index``. The default is the tail."""
        index = _resolve_index(index, self._size)
        if index == 0:
            node = self._head
            assert node is not None
            self._head = node.next
            if self._head is None:
                self._tail = None
            self._size -= 1
            return node.value
        previous = self._node_at(index - 1)
        node = previous.next
        assert node is not None
        previous.next = node.next
        if node.next is None:
            self._tail = previous
        self._size -= 1
        return node.value

    def visualize(self) -> str:
        """Return the list as ``[value] -> [value] -> None``."""
        if self._size == 0:
            return "empty"
        body = " -> ".join(f"[{value}]" for value in self)
        return f"{body} -> None"

    def _node_at(self, index: int) -> _Node[T]:
        node = self._head
        for _ in range(index):
            assert node is not None
            node = node.next
        assert node is not None
        return node


class DoublyLinkedList(Generic[T]):
    """A list whose nodes point toward both neighbours."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _DoubleNode[T] | None = None
        self._tail: _DoubleNode[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __getitem__(self, index: int) -> T:
        return self.get(index)

    def append(self, value: T) -> None:
        """Add ``value`` at the tail."""
        node = _DoubleNode(value)
        node.prev = self._tail
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Add ``value`` at the head."""
        node = _DoubleNode(value)
        node.next = self._head
        if self._head is None:
            self._tail = node
        else:
            self._head.prev = node
        self._head = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert ``value`` at ``index``. An index past the end appends."""
        index = _resolve_insert_index(index, self._size)
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        current = self._node_at(index)
        node = _DoubleNode(value)
        previous = current.prev
        assert previous is not None
        node.prev = previous
        node.next = current
        previous.next = node
        current.prev = node
        self._size += 1

    def get(self, index: int) -> T:
        """Return the value at ``index``."""
        return self._node_at(_resolve_index(index, self._size)).value

    def pop(self, index: int = -1) -> T:
        """Remove and return the value at ``index``. The default is the tail."""
        index = _resolve_index(index, self._size)
        node = self._node_at(index)
        self._unlink(node)
        return node.value

    def visualize(self) -> str:
        """Return the list as ``[value] <-> [value]``."""
        if self._size == 0:
            return "empty"
        return " <-> ".join(f"[{value}]" for value in self)

    def _node_at(self, index: int) -> _DoubleNode[T]:
        if index <= self._size // 2:
            node = self._head
            for _ in range(index):
                assert node is not None
                node = node.next
        else:
            node = self._tail
            for _ in range(self._size - 1 - index):
                assert node is not None
                node = node.prev
        assert node is not None
        return node

    def _unlink(self, node: _DoubleNode[T]) -> None:
        if node.prev is None:
            self._head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self._tail = node.prev
        else:
            node.next.prev = node.prev
        self._size -= 1


class CircularLinkedList(Generic[T]):
    """A list whose tail points back at the head."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        for _ in range(self._size):
            assert node is not None
            yield node.value
            node = node.next

    def prepend(self, value: T) -> None:
        """Add ``value`` at the head."""
        node = _Node(value)
        if self._head is None or self._tail is None:
            self._link_head(node)
            return
        node.next = self._head
        self._tail.next = node
        self._head = node
        self._size += 1

    def append(self, value: T) -> None:
        """Add ``value`` just before the head."""
        node = _Node(value)
        if self._head is None or self._tail is None:
            self._link_head(node)
            return
        node.next = self._head
        self._tail.next = node
        self._tail = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert ``value`` at ``index``. An index past the end appends."""
        index = _resolve_insert_index(index, self._size)
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        previous = self._node_at(index - 1)
        node = _Node(value)
        node.next = previous.next
        previous.next = node
        self._size += 1

    def __getitem__(self, index: int) -> T:
        return self.get(index)

    def get(self, index: int) -> T:
        """Return the value at ``index``."""
        return self._node_at(_resolve_index(index, self._size)).value

    def pop(self, index: int | None = None) -> T:
        """Remove and return one value. Omitting ``index`` removes the head."""
        if self._head is None or self._tail is None:
            raise EmptyStructureError("The list is empty.")
        index = 0 if index is None else _resolve_index(index, self._size)
        if index == 0:
            value = self._head.value
            if self._size == 1:
                self._head = None
                self._tail = None
            else:
                self._head = self._head.next
                assert self._tail is not None
                self._tail.next = self._head
            self._size -= 1
            return value
        previous = self._node_at(index - 1)
        node = previous.next
        assert node is not None
        previous.next = node.next
        if node is self._tail:
            self._tail = previous
        assert self._tail is not None
        self._tail.next = self._head
        self._size -= 1
        return node.value

    def rotate(self, steps: int = 1) -> None:
        """Move the head forward by ``steps`` nodes. A negative count moves backward."""
        if self._size == 0 or self._head is None or self._tail is None:
            return
        forward = steps % self._size
        for _ in range(forward):
            self._tail = self._head
            assert self._head is not None
            self._head = self._head.next

    def visualize(self) -> str:
        """Return one lap, ending back on the head."""
        if self._size == 0 or self._head is None:
            return "empty"
        body = " -> ".join(f"[{value}]" for value in self)
        return f"{body} -> [{self._head.value}]"

    def _link_head(self, node: _Node[T]) -> None:
        node.next = node
        self._head = node
        self._tail = node
        self._size += 1

    def _node_at(self, index: int) -> _Node[T]:
        node = self._head
        for _ in range(index):
            assert node is not None
            node = node.next
        assert node is not None
        return node
