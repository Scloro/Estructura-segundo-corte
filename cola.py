
"""
cola.py
Implementación de cola (FIFO) usando lista enlazada con punteros head/tail.
"""

class QueueNode:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.head = None  # front
        self.tail = None  # rear
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def enqueue(self, value):
        node = QueueNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        val = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return val

    def peek(self):
        return None if self.is_empty() else self.head.value

    def to_list(self):
        out = []
        curr = self.head
        while curr:
            out.append(curr.value)
            curr = curr.next
        return out

if __name__ == "__main__":
    q = Queue()
    q.enqueue(1); q.enqueue(2); q.enqueue(3)
    print("Queue:", q.to_list())
    print("Dequeue:", q.dequeue())
    print("After dequeue:", q.to_list())
