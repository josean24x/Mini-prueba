# gui/app_gui.py
# Interfaz gráfica del Sistema de Notificaciones Empresariales.
# Permite seleccionar canal de envío, tipo de registro y visualizar los mensajes almacenados.
# Aplica los principios SOLID:
# - ISP: la GUI tiene una única responsabilidad: interactuar con el usuario.
# - DIP: depende de abstracciones (IRegistro) a través de sus implementaciones.
# - Ley de Deméter: se comunica solo con el ServicioNotificacion, sin acceder a detalles internos.

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# Importación de canales
from canales.correo_notificador import CorreoNotificador
from canales.sms_notificador import SMSNotificador
from canales.chat_notificador import ChatNotificador

# Importación de registros
from registro.registro_consola import RegistroConsola
from registro.registro_archivo import RegistroArchivo
from registro.registro_json import RegistroJSON

# Servicio principal
from servicios.servicio_notificacion import ServicioNotificacion


class AppNotificaciones(tk.Tk):
    def __init__(self):
        super().__init__()

        # Configuración básica de la ventana
        self.title("Sistema de Notificaciones Empresariales")
        self.geometry("550x500")
        self.config(padx=20, pady=20)

        # ======== Selección del canal ========
        ttk.Label(self, text="Seleccionar canal de envío:").pack(pady=5)
        self.combo_canal = ttk.Combobox(self, values=["Correo", "SMS", "Chat"])
        self.combo_canal.current(0)
        self.combo_canal.pack(pady=5)

        # ======== Selección del tipo de registro ========
        ttk.Label(self, text="Seleccionar método de registro:").pack(pady=5)
        self.combo_registro = ttk.Combobox(self, values=["Consola", "Archivo", "JSON"])
        self.combo_registro.current(2)  # JSON como predeterminado
        self.combo_registro.pack(pady=5)

        # ======== Área de texto ========
        ttk.Label(self, text="Escribir mensaje:").pack(pady=5)
        self.txt_mensaje = tk.Text(self, height=6, width=60)
        self.txt_mensaje.pack(pady=5)

        # ======== Botones ========
        frame_botones = ttk.Frame(self)
        frame_botones.pack(pady=10)

        ttk.Button(frame_botones, text="Enviar", command=self.enviar_mensaje).grid(row=0, column=0, padx=5)
        ttk.Button(frame_botones, text="Ver registros JSON", command=self.ver_registros_json).grid(row=0, column=1, padx=5)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_campos).grid(row=0, column=2, padx=5)

        # ======== Área de salida ========
        ttk.Label(self, text="Salida del sistema:").pack(pady=5)
        self.txt_salida = scrolledtext.ScrolledText(self, height=10, width=65, state='disabled')
        self.txt_salida.pack(pady=5)

    # ===================== MÉTODOS PRINCIPALES =====================

    def enviar_mensaje(self):
        """Envía el mensaje utilizando el canal y el registro seleccionados."""
        canal = self.combo_canal.get()
        tipo_registro = self.combo_registro.get()
        mensaje = self.txt_mensaje.get("1.0", tk.END).strip()

        if not mensaje:
            messagebox.showwarning("Advertencia", "Debe escribir un mensaje antes de enviarlo.")
            return

        # Selección del canal (DIP en acción)
        if canal == "Correo":
            notificador = CorreoNotificador()
        elif canal == "SMS":
            notificador = SMSNotificador()
        else:
            notificador = ChatNotificador()

        # Selección del tipo de registro
        if tipo_registro == "Consola":
            registro = RegistroConsola()
        elif tipo_registro == "Archivo":
            registro = RegistroArchivo()
        else:
            registro = RegistroJSON()

        # Inyección de dependencias en el servicio principal
        servicio = ServicioNotificacion(notificador, registro, canal)
        servicio.enviar_mensaje(mensaje)

        # Mostrar en la salida
        self._agregar_salida(f"Mensaje enviado por {canal} ({tipo_registro}).")

        # Limpiar mensaje después de enviar
        self.txt_mensaje.delete("1.0", tk.END)
        messagebox.showinfo("Éxito", f"Mensaje enviado por {canal}.")

    def ver_registros_json(self):
        """Abre una nueva ventana para visualizar los mensajes almacenados en JSON."""
        try:
            registro_json = RegistroJSON()
            registros = registro_json.obtener_todos()

            ventana_registros = tk.Toplevel(self)
            ventana_registros.title("Registros almacenados en JSON")
            ventana_registros.geometry("500x400")
            ventana_registros.config(padx=10, pady=10)

            ttk.Label(ventana_registros, text="Mensajes almacenados:", font=("Arial", 10, "bold")).pack(pady=5)

            area_texto = scrolledtext.ScrolledText(ventana_registros, height=18, width=60)
            area_texto.pack(pady=5)

            if not registros:
                area_texto.insert(tk.END, "No hay registros en el archivo JSON.")
            else:
                for i, registro in enumerate(registros, start=1):
                    canal = registro.get("canal", "Desconocido")
                    mensaje = registro.get("mensaje", "")
                    area_texto.insert(tk.END, f"{i}. [{canal}] {mensaje}\n\n")

            area_texto.config(state='disabled')

        except FileNotFoundError:
            messagebox.showerror("Error", "El archivo mensajes.json no existe todavía.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron leer los registros: {e}")

    def limpiar_campos(self):
        """Limpia el área de texto y la salida."""
        self.txt_mensaje.delete("1.0", tk.END)
        self.txt_salida.config(state='normal')
        self.txt_salida.delete("1.0", tk.END)
        self.txt_salida.config(state='disabled')

    def _agregar_salida(self, texto: str):
        """Agrega una línea al área de salida."""
        self.txt_salida.config(state='normal')
        self.txt_salida.insert(tk.END, texto + "\n")
        self.txt_salida.config(state='disabled')
        self.txt_salida.see(tk.END)


# ===================== EJECUCIÓN DIRECTA =====================
if __name__ == "__main__":
    app = AppNotificaciones()
    app.mainloop()