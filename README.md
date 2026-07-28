# Aplicación de Gestión Documental con Chatbot

Sistema de escritorio desarrollado en Python y Tkinter para administrar documentos, fechas de vencimiento, enlaces oficiales y notificaciones.

## Características

- Inicio de sesión y registro de usuarios.
- Gestión y cifrado de documentos.
- Control de fechas de vencimiento.
- Calendario de documentos.
- Exportación de reportes en PDF y Excel.
- Notificaciones por correo electrónico.
- Asistente documental con inteligencia artificial mediante Ollama.

## Tecnologías utilizadas

- Python 3.11
- Tkinter
- SQLite
- Ollama
- Gemma
- PyMuPDF
- ReportLab
- OpenPyXL

## Instalación

Instala las dependencias:

```bash
pip install -r requirements.txt
```

Instala los modelos de Ollama:

```bash
ollama pull gemma4:e2b
ollama pull embeddinggemma:latest
```

Crea un archivo `.env` en la raíz del proyecto:

```env
EMAIL_ORIGEN=correo@example.com
EMAIL_PASSWORD=contraseña_de_aplicacion
```

Ejecuta la aplicación:

```bash
python main.py
```

## Seguridad

Las contraseñas, claves de cifrado, bases de datos y archivos temporales no se incluyen en el repositorio.

## Autor

Daniel Reyna
