"""
TOPIC: Doubly Linked List (DLL)
- What it is: A list where every node has 'prev' and 'next' references.
- Core Advantage: O(1) node deletion given a pointer directly to that node.
"""

class DLNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, val: int) -> None:
        new_node = DLNode(val)
        if not self.head:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    # Technique: O(1) Deletion given direct reference to node
    def delete_node(self, node: DLNode) -> None:
        if not node:
            return
        if node == self.head:
            self.head = node.next
        if node == self.tail:
            self.tail = node.prev
        if node.prev:
            node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev
        node.prev = node.next = None

    def forward_list(self) -> list:
        res, curr = [], self.head
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res

if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.append(10); dll.append(20); dll.append(30)
    print("DLL Forward:", dll.forward_list())  # [10, 20, 30]
    dll.delete_node(dll.head.next)  # Delete 20
    print("After deleting middle node:", dll.forward_list())  # [10, 30]