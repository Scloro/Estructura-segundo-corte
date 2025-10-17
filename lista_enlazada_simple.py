
"""
lista_enlazada_simple.py
Implementación de una lista enlazada simple con métodos básicos.
"""

class Node:
    """Nodo de una lista enlazada simple."""
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"


class SinglyLinkedList:
    """Lista enlazada simple con operaciones básicas."""
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert_at_head(self, value):
        """Inserta un valor al inicio (head). O(1)."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def append(self, value):
        """Inserta al final. O(n)."""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = node
        self._size += 1

    def find(self, value):
        """Busca el primer nodo con 'value'. Devuelve (nodo, índice) o (None, -1)."""
        curr = self.head
        index = 0
        while curr:
            if curr.value == value:
                return curr, index
            curr = curr.next
            index += 1
        return None, -1

    def remove(self, value):
        """
        Elimina la primera ocurrencia de value.
        Devuelve True si fue eliminado, False si no se encontró.
        """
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
            prev = curr
            curr = curr.next
        return False

    def to_list(self):
        out = []
        curr = self.head
        while curr:
            out.append(curr.value)
            curr = curr.next
        return out

    def insert_at(self, index, value):
        """Inserta value en la posición index. Si index >= size -> append."""
        if index <= 0:
            self.insert_at_head(value)
            return
        if index >= self._size:
            self.append(value)
            return
        node = Node(value)
        curr = self.head
        prev = None
        i = 0
        while i < index:
            prev = curr
            curr = curr.next
            i += 1
        prev.next = node
        node.next = curr
        self._size += 1

    def __repr__(self):
        return "->".join(str(v) for v in self.to_list()) or "Empty"


if __name__ == "__main__":
    lst = SinglyLinkedList()
    print("Empty?", lst.is_empty())
    lst.insert_at_head(10)
    lst.insert_at_head(5)
    lst.append(20)
    lst.append(30)
    print("Lista:", lst)  # 5->10->20->30
    print("Size:", lst.size())
    node, idx = lst.find(20)
    print("Encontrado:", node, "en idx", idx)
    lst.insert_at(2, 15)
    print("Después insert_at(2,15):", lst)
    lst.remove(10)
    print("Después remove(10):", lst)
