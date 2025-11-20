# registro/registro_json.py
# Implementa almacenamiento persistente en un archivo JSON.
# Cumple con el principio DIP al implementar la interfaz IRegistro,
# y con la Ley de Deméter al encapsular completamente la lógica de persistencia.

import json
import os
from interfaces.i_registro import IRegistro

class RegistroJSON(IRegistro):
    def __init__(self, archivo: str = "mensajes.json"):
        self.archivo = archivo
        # Si el archivo no existe, se crea un JSON vacío.
        if not os.path.exists(self.archivo):
            with open(self.archivo, "w", encoding="utf-8") as f:
                json.dump([], f, indent=4)

    def registrar(self, mensaje: str, canal: str = "Especial") -> None:
        """Agrega un nuevo mensaje al archivo JSON."""
        nuevo_registro = {
            "canal": canal,
            "mensaje": mensaje
        }

        # Leer registros existentes
        with open(self.archivo, "r", encoding="utf-8") as f:
            registros = json.load(f)

        # Agregar el nuevo registro
        registros.append(nuevo_registro)

        # Guardar los registros actualizados
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(registros, f, indent=4, ensure_ascii=False)

        print(f"Mensaje almacenado en {self.archivo}: {mensaje}")

    def obtener_todos(self):
        """Devuelve la lista completa de mensajes almacenados."""
        with open(self.archivo, "r", encoding="utf-8") as f:
            return json.load(f)