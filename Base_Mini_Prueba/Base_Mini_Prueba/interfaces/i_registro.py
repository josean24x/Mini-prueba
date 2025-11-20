# interfaces/i_registro.py
# Define la interfaz para el registro de actividades o mensajes enviados.
# Las implementaciones pueden registrar en consola, archivo, base de datos, etc.

from abc import ABC, abstractmethod

class IRegistro(ABC):
    @abstractmethod
    def registrar(self, mensaje: str, canal: str = "Especial") -> None:
        """Registra el mensaje enviado."""
        pass
