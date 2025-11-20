# canales/sms_notificador.py
# Implementa la interfaz INotificador para el canal SMS.

from interfaces.i_notificador import INotificador

class SMSNotificador(INotificador):
    def enviar(self, mensaje: str) -> None:
        print(f"[SMS] Mensaje enviado: {mensaje}")