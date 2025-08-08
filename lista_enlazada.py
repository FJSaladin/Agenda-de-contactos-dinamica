
from nodo import Nodo

class ListaEnlazadaAgenda:
    def __init__(self):
        self.cabeza = None

    def agregar_contacto(self, contacto):
        nuevo_nodo = Nodo(contacto)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        print(f"Contacto '{contacto.nombre}' agregado correctamente.")

    def eliminar_contacto(self, nombre):
        actual = self.cabeza
        anterior = None

        while actual:
            if actual.contacto.nombre == nombre:
                if anterior:
                    anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                print(f"Contacto '{nombre}' eliminado correctamente.")
                return
            anterior = actual
            actual = actual.siguiente

        print(f"Contacto '{nombre}' no encontrado.")

    def mostrar_contactos(self):
        if not self.cabeza:
            print("Agenda vacía.")
            return

        actual = self.cabeza
        print("Lista de contactos:")
        while actual:
            print(actual.contacto)
            actual = actual.siguiente
