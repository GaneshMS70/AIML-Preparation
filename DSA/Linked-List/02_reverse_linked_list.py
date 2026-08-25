"""
TOPIC: Reversing a Singly Linked List
- Goal: Flip all pointers so the tail becomes the new head.
- Techniques:
  1. 3-Pointer Iterative: O(n) Time | O(1) Space
  2. Recursive: O(n) Time | O(n) Call Stack Space
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# TECHNIQUE 1: 3-Pointer Iterative (Optimal Space)
def reverse_iterative(head: Node) -> Node:
    prev = None
    curr = head
    while curr:
        nxt = curr.next      # 1. Save future reference
        curr.next = prev     # 2. Reverse link
        prev = curr          # 3. Move prev step forward
        curr = nxt           # 4. Move curr step forward
    return prev

# TECHNIQUE 2: Recursive (Bottom-Up)
def reverse_recursive(head: Node) -> Node:
    if not head or not head.next:
        return head
    
    new_head = reverse_recursive(head.next)
    head.next.next = head    # Make next node point back to current
    head.next = None         # Break original forward link
    return new_head

def print_list(node: Node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)

if __name__ == "__main__":
    # Build: 1 -> 2 -> 3 -> 4 -> None
    head1 = Node(1, Node(2, Node(3, Node(4))))
    print("Iterative Reverse:")
    print_list(reverse_iterative(head1))

    head2 = Node(10, Node(20, Node(30)))
    print("Recursive Reverse:")
    print_list(reverse_recursive(head2))