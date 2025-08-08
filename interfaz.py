from contacto import Contacto
from lista_enlazada import ListaEnlazadaAgenda
from validador import Validador

class InterfazAgenda:
    def __init__(self):
        self.agenda = ListaEnlazadaAgenda()

    def mostrar_menu(self):
        print("\n--- AGENDA DE CONTACTOS ---")
        print("1. Agregar nuevo contacto")
        print("2. Eliminar contacto")
        print("3. Ver Lista de contactos")
        print("4. Salir")

    def ejecutar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Selecciona una opción: ").strip()

            acciones = {
                "1": self.agregar_contacto,
                "2": self.eliminar_contacto,
                "3": self.agenda.mostrar_contactos,
                "4": self.salir
            }

            accion = acciones.get(opcion)
            if accion:
                accion()
            else:
                print("\n Opción no válida. Intenta nuevamente.")

    def agregar_contacto(self):
        nombre = self.solicitar_input("Nombre: ", Validador.no_vacio)
        telefono = self.solicitar_input("Teléfono: ", Validador.telefono)
        correo = self.solicitar_input("Correo electrónico: ", Validador.correo)

        contacto = Contacto(nombre, telefono, correo)
        print("\n Verifique la información del contacto:")
        print(contacto)

        if self.confirmar("¿Deseas guardar este contacto? (s/n): "):
            self.agenda.agregar_contacto(contacto)
        else:
            print("Accion cancelada. Contacto no guarada.")

    def eliminar_contacto(self):
        nombre = self.solicitar_input("Nombre del contacto a eliminar: ", Validador.no_vacio)
        actual = self.agenda.cabeza

        while actual:
            if actual.contacto.nombre.lower() == nombre.lower():
                print("\n Contacto encontrado:")
                print(actual.contacto)
                if self.confirmar("¿Realmente desea eliminar este contacto? (s/n): "):
                    self.agenda.eliminar_contacto(nombre)
                else:
                    print("Eliminación cancelada.")
                return
            actual = actual.siguiente

        print(f"\n⚠ Contacto '{nombre}' no encontrado.")

    def salir(self):
        print("\nSaliendo de la agenda. ¡Hasta luego!")
        exit()

    def solicitar_input(self, mensaje, validador):
        while True:
            dato = input(mensaje).strip()
            if validador(dato):
                return dato
            print("⚠ Entrada no válida. Intenta nuevamente.")

    def confirmar(self, mensaje):
        return input(mensaje).strip().lower() == "s"
