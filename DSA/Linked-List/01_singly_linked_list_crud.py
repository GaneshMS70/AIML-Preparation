"""
TOPIC: Singly Linked List - Basic CRUD Operations
- What it is: A linear collection of data nodes where each node points to the next.
- Core use: Dynamic memory allocation without fixed-size array resizing.
"""

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Technique: Insertion at Head (O(1))
    def insert_head(self, val: int) -> None:
        new_node = Node(val, self.head)
        self.head = new_node

    # Technique: Insertion at Tail (O(n))
    def insert_tail(self, val: int) -> None:
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # Technique: Deletion by Value (O(n))
    def delete_value(self, target: int) -> bool:
        if not self.head:
            return False
        if self.head.val == target:
            self.head = self.head.next
            return True
        
        curr = self.head
        while curr.next and curr.next.val != target:
            curr = curr.next
            
        if curr.next:
            curr.next = curr.next.next
            return True
        return False

    def to_list(self) -> list:
        res, curr = [], self.head
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res

if __name__ == "__main__":
    sll = SinglyLinkedList()
    sll.insert_head(20)
    sll.insert_head(10)
    sll.insert_tail(30)
    print("Initial:", sll.to_list())  # [10, 20, 30]
    sll.delete_value(20)
    print("After Deleting 20:", sll.to_list())  # [10, 30]