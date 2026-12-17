"""Recursion with stacks, queues and a singly linked list."""
from collections import deque


def push_to_stack(string, stack, index=0):
    if index == len(string):
        return
    stack.append(string[index])
    push_to_stack(string, stack, index + 1)


def pop_from_stack(stack, result):
    if not stack:
        return
    result.append(stack.pop())
    pop_from_stack(stack, result)


def reverse_string(text):
    stack, result = [], []
    push_to_stack(text, stack)
    pop_from_stack(stack, result)
    return "".join(result)


def move_stack_to_queue(stack, queue):
    if not stack:
        return
    queue.append(stack.pop())
    move_stack_to_queue(stack, queue)


def move_queue_to_stack(queue, stack):
    if not queue:
        return
    stack.append(queue.popleft())
    move_queue_to_stack(queue, stack)


def reverse_stack(stack):
    queue = deque()
    move_stack_to_queue(stack, queue)
    move_queue_to_stack(queue, stack)
    return stack


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build_list(values):
    head = None
    for value in reversed(values):
        node = Node(value)
        node.next = head
        head = node
    return head


def to_text(head):
    parts = []
    while head:
        parts.append(str(head.data))
        head = head.next
    return " -> ".join(parts)


def rotate_left(head, k):
    """Rotate the list left by k places and return the new head."""
    if head is None:
        return None
    length, tail = 1, head
    while tail.next:
        tail = tail.next
        length += 1
    k %= length
    if k == 0:
        return head
    new_tail = head
    for _ in range(k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    tail.next = head
    new_tail.next = None
    return new_head


if __name__ == "__main__":
    print(reverse_string("portfolio"))
    print(reverse_stack([1, 2, 3, 4, 5]))
    numbers = build_list([5, 7, 8, 9, 10])
    print("Original:", to_text(numbers))
    print("Rotated: ", to_text(rotate_left(numbers, 2)))
