
"""
metodos_listas.py
Funciones útiles aplicadas a listas enlazadas (reverse, merge, detect cycle).
Estas funciones trabajan con la implementación simple (Node con .next).
"""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"

def reverse_list(head):
    """Invierte una lista enlazada (iterativo). Devuelve nueva cabeza."""
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

def merge_sorted(head1, head2):
    """Fusiona dos listas ordenadas (ascendente) y devuelve la cabeza resultante."""
    dummy = Node(None)
    tail = dummy
    p, q = head1, head2
    while p and q:
        if p.value <= q.value:
            tail.next = p
            p = p.next
        else:
            tail.next = q
            q = q.next
        tail = tail.next
    tail.next = p or q
    return dummy.next

def has_cycle(head):
    """Detecta ciclo con tortuga y liebre. Devuelve True/False."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False

# Helpers para crear listas desde Python list (solo para pruebas aquí)
def from_pylist(py):
    if not py:
        return None
    head = Node(py[0])
    curr = head
    for v in py[1:]:
        curr.next = Node(v)
        curr = curr.next
    return head

def to_pylist(head):
    out = []
    curr = head
    while curr:
        out.append(curr.value)
        curr = curr.next
    return out

if __name__ == "__main__":
    a = from_pylist([1,3,5])
    b = from_pylist([2,4,6,8])
    merged = merge_sorted(a,b)
    print("Merged:", to_pylist(merged))
    rev = reverse_list(merged)
    print("Reversed:", to_pylist(rev))
    # ciclo
    x = from_pylist([1,2,3])
    x.next.next.next = x.next  # crea ciclo
    print("Has cycle (should be True):", has_cycle(x))
