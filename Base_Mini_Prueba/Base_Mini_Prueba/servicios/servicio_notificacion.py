# servicios/servicio_notificacion.py
# Clase principal que orquesta el envío de notificaciones.
# Aplica el principio DIP al depender solo de las abstracciones INotificador e IRegistro.

from interfaces.i_notificador import INotificador
from interfaces.i_registro import IRegistro

class ServicioNotificacion:
    def __init__(self, notificador: INotificador, registro: IRegistro, canal : str="General"):
        self.notificador = notificador
        self.registro = registro
        self.canal = canal

    def enviar_mensaje(self, mensaje: str) -> None:
        """Envía y registra el mensaje."""
        self.notificador.enviar(mensaje)

        try:
            self.registro.registrar(mensaje,self.canal)
        except TypeError:
            self.registro.registrar(mensaje)