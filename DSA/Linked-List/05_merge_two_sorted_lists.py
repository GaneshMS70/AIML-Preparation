"""
TOPIC: Merge Two Sorted Linked Lists
- Goal: Combine two sorted linked lists into one sorted list.
- Techniques:
  1. Iterative with Dummy Node: O(n + m) Time | O(1) Space
  2. Recursive: O(n + m) Time | O(n + m) Space
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# TECHNIQUE 1: Iterative with Sentinel / Dummy Node
def merge_two_lists_iterative(l1: Node, l2: Node) -> Node:
    dummy = Node(-1)
    tail = dummy

    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    # Attach remaining elements directly
    tail.next = l1 if l1 else l2
    return dummy.next

# TECHNIQUE 2: Recursive
def merge_two_lists_recursive(l1: Node, l2: Node) -> Node:
    if not l1:
        return l2
    if not l2:
        return l1

    if l1.val < l2.val:
        l1.next = merge_two_lists_recursive(l1.next, l2)
        return l1
    else:
        l2.next = merge_two_lists_recursive(l1, l2.next)
        return l2

def print_list(node: Node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)

if __name__ == "__main__":
    # l1: 1 -> 3 -> 5
    # l2: 2 -> 4 -> 6
    l1 = Node(1, Node(3, Node(5)))
    l2 = Node(2, Node(4, Node(6)))

    merged = merge_two_lists_iterative(l1, l2)
    print("Merged Iteratively:")
    print_list(merged)