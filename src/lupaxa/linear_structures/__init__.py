"""Linked lists, stacks, queues, and a deque.

The PyPI distribution name is ``lupaxa-linear-structures``. Import this package as ``lupaxa.linear_structures``. There are no runtime dependencies.
"""

from __future__ import annotations

from lupaxa.linear_structures.deque import LinkedDeque
from lupaxa.linear_structures.exceptions import EmptyStructureError, IndexOutOfRangeError, StructureFullError
from lupaxa.linear_structures.lists import CircularLinkedList, DoublyLinkedList, SinglyLinkedList
from lupaxa.linear_structures.queues import CircularQueue, LinkedQueue, PriorityQueue
from lupaxa.linear_structures.stacks import ArrayStack, LinkedStack
from lupaxa.linear_structures.version import __version__, get_version

__all__ = [
    "ArrayStack",
    "CircularLinkedList",
    "CircularQueue",
    "DoublyLinkedList",
    "EmptyStructureError",
    "IndexOutOfRangeError",
    "LinkedDeque",
    "LinkedQueue",
    "LinkedStack",
    "PriorityQueue",
    "SinglyLinkedList",
    "StructureFullError",
    "__version__",
    "get_version",
]
