"""
TOPIC: Find the Middle of a Linked List
- Goal: Return the middle node in one pass.
- Techniques:
  1. Two-Pass Counting: O(n) Time | O(1) Space
  2. One-Pass Fast/Slow Runner: O(n) Time | O(1) Space
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# TECHNIQUE 1: Count length then traverse half
def find_middle_twopass(head: Node) -> int:
    length = 0
    curr = head
    while curr:
        length += 1
        curr = curr.next
    
    mid_index = length // 2
    curr = head
    for _ in range(mid_index):
        curr = curr.next
    return curr.val if curr else None

# TECHNIQUE 2: Fast and Slow Runner (Optimal single pass)
def find_middle_runner(head: Node) -> int:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next          # moves 1 step
        fast = fast.next.next     # moves 2 steps
    return slow.val if slow else None

if __name__ == "__main__":
    # List: 1 -> 2 -> 3 -> 4 -> 5 -> None
    head = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print("Middle (Two-Pass):", find_middle_twopass(head))  # 3
    print("Middle (Runner):", find_middle_runner(head))      # 3