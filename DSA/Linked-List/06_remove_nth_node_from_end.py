"""
TOPIC: Remove Nth Node From End of List
- Goal: Delete the target node counting from the right in one pass.
- Techniques:
  1. Two-Pass: Compute length L, delete at index (L - n).
  2. One-Pass Window Offset: Maintain an n-step gap between two pointers.
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# TECHNIQUE: One-Pass Offset Window with Dummy Node
def remove_nth_from_end(head: Node, n: int) -> Node:
    dummy = Node(0, head)
    first = dummy
    second = dummy

    # 1. Advance first pointer by n + 1 steps to create gap
    for _ in range(n + 1):
        first = first.next

    # 2. Slide both pointers until first reaches the end
    while first:
        first = first.next
        second = second.next

    # 3. Second is now right before the target node
    second.next = second.next.next
    return dummy.next

def print_list(node: Node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)

if __name__ == "__main__":
    # List: 1 -> 2 -> 3 -> 4 -> 5 -> None, remove 2nd from end (node 4)
    head = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    new_head = remove_nth_from_end(head, 2)
    print("After removing 2nd from end:")
    print_list(new_head)  # [1, 2, 3, 5]