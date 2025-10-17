
"""
pila.py
Implementación de una pila (LIFO) usando lista enlazada y con métodos de manipulación.
"""

class StackNode:
    def __init__(self, value):
        self.value = value
        self.next = None

class Stack:
    """Pila implementada con lista enlazada simple (push/pop en head)."""
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def push(self, value):
        node = StackNode(value)
        node.next = self.top
        self.top = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        val = self.top.value
        self.top = self.top.next
        self._size -= 1
        return val

    def peek(self):
        if self.is_empty():
            return None
        return self.top.value

    def to_list(self):
        out = []
        curr = self.top
        while curr:
            out.append(curr.value)
            curr = curr.next
        return out

if __name__ == "__main__":
    st = Stack()
    st.push(10); st.push(20); st.push(30)
    print("Stack top:", st.peek())
    print("Stack list (top->bottom):", st.to_list())
    print("Pop:", st.pop())
    print("After pop:", st.to_list())
