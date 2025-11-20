# registro/registro_archivo.py
# Implementa la interfaz IRegistro para registrar mensajes en un archivo de texto.

from interfaces.i_registro import IRegistro

class RegistroArchivo(IRegistro):
    def registrar(self, mensaje: str, canal: str = "Especial") -> None:
        with open("mensajes.log", "a", encoding="utf-8") as archivo:
            archivo.write(f"{mensaje}\n")
        print("Registro guardado en archivo.")