<p align="center">
  <a href="https://github.com/lupaxa-developers-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/developers-toolbox/readme-logo.png" alt="Developers Toolbox" />
  </a>
</p>

<h1 align="center">Linear Structures</h1>

Linear Structures provides linked lists, stacks, queues, and a deque. Each one can draw itself as text.

The PyPI name is `lupaxa-linear-structures`. The import path is `lupaxa.linear_structures`.

A constructor argument fills the structure in the order you pass. Omitting it starts empty. `len` is the number of values, and iteration yields those values from the front, or from the bottom of a stack.

## Install

```bash
pip install lupaxa-linear-structures
```

Requires Python 3.11 or newer.

From a checkout of this repository:

```bash
pip install -e .
```

## Lists

`SinglyLinkedList` points only toward the tail. `DoublyLinkedList` points both ways.
`CircularLinkedList` joins the tail back to the head. All three share `append`, `prepend`, `insert`, `get`, and `pop`.

`insert(index, value)` follows the same placement as a Python list. A negative index counts back from the end.
An index past the end appends. `get` and `items[index]` read one value. `pop()` on a singly or doubly linked list removes the tail.
`pop(0)` removes the head. A negative index on `pop` counts from the tail.

```python
from lupaxa.linear_structures import SinglyLinkedList

items = SinglyLinkedList([1, 2, 4])
items.insert(2, 3)
items.prepend(0)
print(list(items))
print(items.pop())
print(items.pop(0))
print(items.get(-1))
print(items.visualize())
```

```text
[0, 1, 2, 3, 4]
4
0
3
[1] -> [2] -> [3] -> None
```

A doubly linked list draws both directions. `items[-1]` is the tail, and `pop(1)` removes the value at that index:

```python
from lupaxa.linear_structures import DoublyLinkedList

items = DoublyLinkedList([1, 2, 3, 4])
print(items[-1])
print(items.pop(1))
print(list(items))
print(items.visualize())
```

```text
4
2
[1, 3, 4]
[1] <-> [3] <-> [4]
```

A circular list uses the same indexed methods. `pop()` with no index removes the head.
`rotate(1)` moves the head forward one step. `rotate(-1)` moves it backward. The drawing is one lap and then the head again.

```python
from lupaxa.linear_structures import CircularLinkedList

items = CircularLinkedList([1, 2, 3])
items.rotate(1)
print(list(items))
items.rotate(-1)
print(items.pop())
print(items.visualize())
items.prepend(1)
items.insert(2, 4)
print(list(items))
print(items.get(-1))
print(items.pop(-1))
```

```text
[2, 3, 1]
1
[2] -> [3] -> [2]
[1, 2, 4, 3]
3
3
```

An empty list draws `empty`.

## Stacks

`ArrayStack` stores values in an array. `LinkedStack` stores them as nodes.
Both put the last pushed value on top. `peek` reads that value, and `pop` removes it.
Iteration runs from the first pushed value to the top.

```python
from lupaxa.linear_structures import ArrayStack

stack = ArrayStack([1, 2])
stack.push(3)
print(stack.peek())
print(stack.pop())
print(list(stack))
print(stack.visualize())
```

```text
3
3
[1, 2]
top
[2]
[1]
bottom
```

`LinkedStack([1, 2])` draws the same picture. An empty stack draws `empty`.

## Queues

`LinkedQueue` is first in, first out. `enqueue` adds at the back. `dequeue` and `peek` use the front.

```python
from lupaxa.linear_structures import LinkedQueue

queue = LinkedQueue(["a", "b"])
print(queue.peek())
print(queue.dequeue())
print(list(queue))
print(queue.visualize())
```

```text
a
b
['b']
front [b] back
```

`CircularQueue` keeps a fixed number of slots. The first argument is that capacity, and it must be at least `1`.
A second argument fills those slots from the front. `is_full()` is true when every slot is in use.
`enqueue` on a full queue raises `StructureFullError`. After a `dequeue`, that slot can be filled again.

```python
from lupaxa.linear_structures import CircularQueue

queue = CircularQueue(2, [1, 2])
print(queue.is_full())
print(queue.dequeue())
queue.enqueue(3)
print(list(queue))
print(queue.visualize())
```

```text
True
1
[2, 3]
front [2] -> [3] back
```

`PriorityQueue` returns the lowest `priority` first. Equal priorities leave in the order they arrived.
`enqueue` takes the value first and the priority as a keyword. `peek()` returns the next value, and `peek_priority()` returns its priority.
Iteration and `visualize()` follow that same leave order. A whole number is drawn without a decimal.
`PriorityQueue([("first", 1), ("later", 2)])` starts from value and priority pairs.

```python
from lupaxa.linear_structures import PriorityQueue

queue = PriorityQueue()
queue.enqueue("later", priority=2)
queue.enqueue("first", priority=1)
queue.enqueue("also-first", priority=1)
print(queue.dequeue())
print(queue.dequeue())
print(queue.peek())
print(queue.peek_priority())
print(queue.visualize())
```

```text
first
also-first
later
2
next
[later] (2)
```

## Deque

`LinkedDeque` adds and removes at either end. `push_front` and `pop_front` use the front.
`push_back` and `pop_back` use the back. `peek_front` and `peek_back` read those ends without removing them.
`LinkedDeque([1, 2, 3])` starts with those values from front to back.

```python
from lupaxa.linear_structures import LinkedDeque

items = LinkedDeque()
items.push_back(2)
items.push_front(1)
items.push_back(3)
print(items.peek_front(), items.peek_back())
print(items.visualize())
print(items.pop_front())
print(items.pop_back())
print(list(items))
```

```text
1 3
front [1] <-> [2] <-> [3] back
1
3
[2]
```

## Errors

Reading or removing from an empty structure raises `EmptyStructureError`. The message names the structure:

```text
The list is empty.
The stack is empty.
The queue is empty.
The deque is empty.
```

```python
from lupaxa.linear_structures import EmptyStructureError, SinglyLinkedList

items = SinglyLinkedList()
try:
    items.pop()
except EmptyStructureError as err:
    print(err)
```

```text
The list is empty.
```

An index that does not point at an element raises `IndexOutOfRangeError`, which is an `IndexError`. The message keeps the index you passed:

```python
items.append(1)
items.get(4)
```

```text
Index 4 is outside the list.
```

A circular queue constructed with a capacity below 1 raises `ValueError`:

```text
Capacity must be at least 1.
```

Filling every slot and enqueueing again raises `StructureFullError`:

```text
The queue is full.
```

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
