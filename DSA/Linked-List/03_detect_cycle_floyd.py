"""
TOPIC: Cycle Detection in Linked List
- Goal: Determine if a list contains an infinite loop and find the cycle's starting node.
- Techniques:
  1. Hash Set: O(n) Time | O(n) Space
  2. Floyd's Tortoise & Hare: O(n) Time | O(1) Space
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# TECHNIQUE 1: Hash Set Lookup
def has_cycle_hashset(head: Node) -> bool:
    visited = set()
    curr = head
    while curr:
        if curr in visited:
            return True
        visited.add(curr)
        curr = curr.next
    return False

# TECHNIQUE 2: Floyd's Fast & Slow Pointers (Two-Pointer)
def has_cycle_floyd(head: Node) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next          # 1 step
        fast = fast.next.next     # 2 steps
        if slow == fast:
            return True           # Pointers met inside loop
    return False

# BONUS: Find the Cycle's Starting Node
def detect_cycle_start(head: Node) -> Node:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            # Phase 2: Reset one pointer to head
            ptr1 = head
            ptr2 = slow
            while ptr1 != ptr2:
                ptr1 = ptr1.next
                ptr2 = ptr2.next
            return ptr1  # Starting point of cycle
    return None

if __name__ == "__main__":
    # Create cycle: 1 -> 2 -> 3 -> 4 -> back to 2
    n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)
    n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n2

    print("Has Cycle (Floyd):", has_cycle_floyd(n1))
    start_node = detect_cycle_start(n1)
    print("Cycle Starts At Node Value:", start_node.val if start_node else "No Cycle")