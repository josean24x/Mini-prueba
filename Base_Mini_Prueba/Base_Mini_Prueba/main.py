# main.py
# Punto de entrada del sistema. Inicia la interfaz gráfica.

from gui.app_gui import AppNotificaciones

if __name__ == "__main__":
    app = AppNotificaciones()
    app.mainloop()