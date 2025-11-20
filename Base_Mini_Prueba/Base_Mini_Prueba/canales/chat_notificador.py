# canales/chat_notificador.py
# Implementa la interfaz INotificador para un sistema de chat interno o empresarial.

from interfaces.i_notificador import INotificador

class ChatNotificador(INotificador):
    def enviar(self, mensaje: str) -> None:
        print(f"[Chat Interno] Mensaje enviado: {mensaje}")
