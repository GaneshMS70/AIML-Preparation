"""
TOPIC: Circular Linked List (CLL)
- What it is: The tail node points back to the head node instead of None.
- Core use: Round-robin scheduling, repeating playlist loops.
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Technique: Append in O(n) without tail pointer
    def append(self, val: int) -> None:
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        
        curr = self.head
        while curr.next != self.head:
            curr = curr.next
            
        curr.next = new_node
        new_node.next = self.head

    # Technique: Safe Circular Traversal
    def to_list(self) -> list:
        if not self.head:
            return []
        res = []
        curr = self.head
        while True:
            res.append(curr.val)
            curr = curr.next
            if curr == self.head:
                break
        return res

if __name__ == "__main__":
    cll = CircularLinkedList()
    cll.append(10)
    cll.append(20)
    cll.append(30)
    print("Circular List Traversal:", cll.to_list())  # [10, 20, 30]