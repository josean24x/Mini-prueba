# Sistema de Notificaciones Empresariales  
Curso: Programación II – Semana 7  
Tema: Aplicación de los principios SOLID (ISP, DIP y Ley de Deméter)

---

## Descripción general

Este proyecto demuestra cómo aplicar los principios de diseño orientado a objetos SOLID en un sistema funcional con interfaz gráfica.  
El sistema permite enviar notificaciones por distintos canales (Correo, SMS o Chat) y registrar los mensajes mediante diferentes métodos (Consola, Archivo o JSON).

El proyecto incluye una interfaz gráfica desarrollada en Tkinter que permite la selección de canales y registros, así como la visualización de los mensajes almacenados en formato JSON.

---

## Estructura del proyecto

notificaciones/
│
├── main.py
│
├── gui/
│ └── app_gui.py
│
├── interfaces/
│ ├── i_notificador.py
│ └── i_registro.py
│
├── canales/
│ ├── correo_notificador.py
│ ├── sms_notificador.py
│ └── chat_notificador.py
│
├── registro/
│ ├── registro_consola.py
│ ├── registro_archivo.py
│ └── registro_json.py
│
└── servicios/
└── servicio_notificacion.py


---

## Ejecución del sistema

### Requisitos
- Python 3.10 o superior  
- No requiere librerías externas adicionales

### Pasos de ejecución
1. Abrir la carpeta del proyecto `notificaciones/` en Visual Studio Code o en una terminal.  
2. Ejecutar el archivo principal con el siguiente comando:

   ```bash
   python main.py
