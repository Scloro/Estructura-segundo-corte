
"""
lista_doblemente_enlazada.py
Lista doblemente enlazada con operaciones básicas y manejo de tail.
"""

class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert_at_head(self, value):
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self._size += 1

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self._size += 1

    def find(self, value):
        curr = self.head
        idx = 0
        while curr:
            if curr.value == value:
                return curr, idx
            curr = curr.next
            idx += 1
        return None, -1

    def remove(self, value):
        curr = self.head
        while curr:
            if curr.value == value:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    self.head = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                else:
                    self.tail = curr.prev
                self._size -= 1
                return True
            curr = curr.next
        return False

    def to_list_forward(self):
        out = []
        curr = self.head
        while curr:
            out.append(curr.value)
            curr = curr.next
        return out

    def to_list_backward(self):
        out = []
        curr = self.tail
        while curr:
            out.append(curr.value)
            curr = curr.prev
        return out

    def __repr__(self):
        return "<->".join(str(v) for v in self.to_list_forward()) or "Empty"


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.insert_at_head(10)
    dll.insert_at_head(5)
    dll.append(20)
    dll.append(30)
    print("Forward:", dll.to_list_forward())
    print("Backward:", dll.to_list_backward())
    print("Lista:", dll)
    dll.remove(20)
    print("Después remove(20):", dll)
