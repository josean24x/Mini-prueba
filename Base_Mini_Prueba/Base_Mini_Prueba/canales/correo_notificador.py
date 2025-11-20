# canales/correo_notificador.py
# Implementa la interfaz INotificador para enviar mensajes simulados por correo electrónico.

from interfaces.i_notificador import INotificador

class CorreoNotificador(INotificador):
    def enviar(self, mensaje: str) -> None:
        print(f"[Correo] Mensaje enviado: {mensaje}")
