# registro/registro_consola.py
# Implementa la interfaz IRegistro para registrar los mensajes en la consola.

from interfaces.i_registro import IRegistro

class RegistroConsola(IRegistro):
    def registrar(self, mensaje: str, canal: str = "Especial") -> None:
        print(f"Registro en consola: {mensaje}")