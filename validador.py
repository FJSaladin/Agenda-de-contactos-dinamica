import re

class Validador:
    @staticmethod
    def no_vacio(valor):
        return bool(valor)

    @staticmethod
    def telefono(valor):
        return valor.isdigit()

    @staticmethod
    def correo(valor):
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(patron, valor)
