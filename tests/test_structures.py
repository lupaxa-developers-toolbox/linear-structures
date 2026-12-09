"""Lists, stacks, queues, and the deque."""

from __future__ import annotations

import pytest

from lupaxa.linear_structures import (
    ArrayStack,
    CircularLinkedList,
    CircularQueue,
    DoublyLinkedList,
    EmptyStructureError,
    IndexOutOfRangeError,
    LinkedDeque,
    LinkedQueue,
    LinkedStack,
    PriorityQueue,
    SinglyLinkedList,
    StructureFullError,
)


def test_singly_linked_list_inserts_and_pops() -> None:
    items = SinglyLinkedList([1, 2, 4])
    items.insert(2, 3)
    items.prepend(0)
    assert list(items) == [0, 1, 2, 3, 4]
    tail = items.pop()
    assert tail == 4
    head = items.pop(0)
    assert head == 0
    assert items.get(-1) == 3
    assert items.visualize() == "[1] -> [2] -> [3] -> None"


def test_doubly_linked_list_reaches_the_tail_quickly() -> None:
    items = DoublyLinkedList([1, 2, 3, 4])
    assert items[-1] == 4
    removed = items.pop(1)
    assert removed == 2
    assert list(items) == [1, 3, 4]
    assert items.visualize() == "[1] <-> [3] <-> [4]"


def test_circular_list_rotates_one_lap() -> None:
    items = CircularLinkedList([1, 2, 3])
    assert list(items) == [1, 2, 3]
    items.rotate(1)
    assert list(items) == [2, 3, 1]
    items.rotate(-1)
    assert list(items) == [1, 2, 3]
    head = items.pop()
    assert head == 1
    assert items.visualize() == "[2] -> [3] -> [2]"
    items.prepend(1)
    items.insert(2, 4)
    assert list(items) == [1, 2, 4, 3]
    assert items.get(-1) == 3
    tail = items.pop(-1)
    assert tail == 3


def test_empty_list_and_a_bad_index_raise() -> None:
    items = SinglyLinkedList[int]()
    with pytest.raises(EmptyStructureError, match="The list is empty."):
        items.pop()
    items.append(1)
    with pytest.raises(IndexOutOfRangeError, match="Index 4 is outside the list."):
        items.get(4)


def test_stacks_share_push_and_pop() -> None:
    for stack in (ArrayStack([1]), LinkedStack([1])):
        stack.push(2)
        assert stack.peek() == 2
        top = stack.pop()
        assert top == 2
        assert list(stack) == [1]
        assert stack.visualize().splitlines()[0] == "top"
    with pytest.raises(EmptyStructureError, match="The stack is empty."):
        ArrayStack[int]().pop()


def test_linked_queue_is_first_in_first_out() -> None:
    queue = LinkedQueue[str]()
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.peek() == "a"
    assert queue.dequeue() == "a"
    assert queue.visualize() == "front [b] back"


def test_circular_queue_stops_when_full() -> None:
    queue = CircularQueue[int](2)
    queue.enqueue(1)
    queue.enqueue(2)
    assert queue.is_full()
    with pytest.raises(StructureFullError, match="The queue is full."):
        queue.enqueue(3)
    assert queue.dequeue() == 1
    queue.enqueue(3)
    assert list(queue) == [2, 3]
    with pytest.raises(ValueError, match="Capacity must be at least 1."):
        CircularQueue[int](0)


def test_priority_queue_breaks_ties_by_arrival() -> None:
    queue = PriorityQueue[str]()
    queue.enqueue("later", priority=2)
    queue.enqueue("first", priority=1)
    queue.enqueue("also-first", priority=1)
    assert queue.dequeue() == "first"
    assert queue.dequeue() == "also-first"
    assert queue.peek() == "later"
    assert queue.peek_priority() == 2
    assert list(queue) == ["later"]
    assert queue.visualize() == "next\n[later] (2)"
    built = PriorityQueue([("first", 1), ("later", 2)])
    assert built.dequeue() == "first"
    assert list(LinkedQueue(["a", "b"])) == ["a", "b"]
    assert list(CircularQueue(2, [1, 2])) == [1, 2]
    assert list(LinkedDeque([1, 2, 3])) == [1, 2, 3]


def test_deque_uses_both_ends() -> None:
    items = LinkedDeque[int]()
    items.push_back(2)
    items.push_front(1)
    items.push_back(3)
    assert items.peek_front() == 1
    assert items.peek_back() == 3
    assert items.pop_back() == 3
    assert items.pop_front() == 1
    assert list(items) == [2]
    assert items.visualize() == "front [2] back"
    items.pop_front()
    with pytest.raises(EmptyStructureError, match="The deque is empty."):
        items.pop_back()
