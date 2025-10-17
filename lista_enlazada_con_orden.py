
"""
lista_enlazada_con_orden.py
Lista enlazada que mantiene orden ascendente al insertar (inserción ordenada).
"""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"

class OrderedLinkedList:
    """Mantiene los elementos ordenados (ascendente) al insertarlos."""
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert(self, value):
        """Inserta manteniendo orden ascendente."""
        node = Node(value)
        if self.head is None or self.head.value >= value:
            node.next = self.head
            self.head = node
            self._size += 1
            return
        curr = self.head
        while curr.next and curr.next.value < value:
            curr = curr.next
        node.next = curr.next
        curr.next = node
        self._size += 1

    def find(self, value):
        curr = self.head
        idx = 0
        while curr:
            if curr.value == value:
                return curr, idx
            if curr.value > value:
                # Si sobrepasamos, no está presente (optimización en lista ordenada)
                return None, -1
            curr = curr.next
            idx += 1
        return None, -1

    def to_list(self):
        out = []
        curr = self.head
        while curr:
            out.append(curr.value)
            curr = curr.next
        return out

    def remove(self, value):
        curr = self.head
        prev = None
        while curr:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                self._size -= 1
                return True
            if curr.value > value:
                return False
            prev = curr
            curr = curr.next
        return False


if __name__ == "__main__":
    ol = OrderedLinkedList()
    for v in [10, 5, 7, 3, 8]:
        ol.insert(v)
    print("Lista ordenada:", ol.to_list())
    print("Buscar 7:", ol.find(7))
    ol.remove(5)
    print("Después remove(5):", ol.to_list())
