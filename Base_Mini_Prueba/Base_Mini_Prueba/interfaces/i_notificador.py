# interfaces/i_notificador.py
# Define una interfaz abstracta para todos los tipos de notificadores.
# Cada clase concreta (Correo, SMS, Chat, etc.) debe implementar este contrato.

from abc import ABC, abstractmethod

class INotificador(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> None:
        """Envía una notificación al canal correspondiente."""
        pass