
"""
lista_enlazada_sin_orden.py
Implementación y ejemplos donde el orden no está garantizado (lista simple estándar).
Se reutiliza la SinglyLinkedList con ejemplos orientados a uso general.
"""

from lista_enlazada_simple import SinglyLinkedList

def ejemplo_desorden():
    lst = SinglyLinkedList()
    lst.append("c")
    lst.insert_at_head("b")
    lst.append("a")
    lst.insert_at(1, "x")
    print("Contenido (sin orden lógico garantizado):", lst)
    # Búsqueda y eliminación
    print("Eliminar 'x':", lst.remove("x"))
    print("Contenido ahora:", lst)

if __name__ == "__main__":
    ejemplo_desorden()
