# Asistente de consola con Claude y herramientas

Proyecto de aprendizaje en Python: un chat de consola que usa la API de Claude
y una **herramienta** (tool use) para consultar saldos de usuarios.

> Es un proyecto pequeño que hice mientras sigo el curso *Building with the Claude API*.
> Los saldos son datos de prueba inventados.

## Qué hace

- Conversa por consola con Claude y muestra la respuesta en *streaming* (palabra a palabra).
- Claude puede llamar a la función `consultar_saldo` cuando le preguntas por el saldo de alguien.
- Puede consultar varios usuarios en una sola pregunta.
- Mantiene el historial de la conversación.
- Comandos: `/reset` borra el historial y `salir` cierra el programa.

Ejemplo:

```
Tú: ¿Cuánto saldo tienen Ana y Luis?
Claude: Ana tiene 150.5 y Luis tiene 80.
```

## Lo que he aprendido con este proyecto

- Cómo funciona el bucle de *tool use*: Claude pide una herramienta, yo la ejecuto
  y le devuelvo el resultado con `tool_result`.
- Que Claude puede pedir varias herramientas a la vez y hay que responder a todas.
- Cómo guardar el historial de mensajes, porque la API no recuerda nada entre llamadas.
- Streaming de respuestas, gestión de errores de la API y uso de `.env` para la clave.

## Requisitos

- Python 3.10 o superior (probado con Python 3.12.7)
- Una API key de Anthropic

## Instalación y uso (Windows PowerShell)

```
git clone https://github.com/Kin-orozco/asistente-claude-herramientas.git
cd asistente-claude-herramientas

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Crea un archivo `.env` en la carpeta del proyecto con tu clave:

```
ANTHROPIC_API_KEY=tu_clave_aquí
```

Ejecuta el programa:

```
python main.py
```

## Tecnologías

Python · Anthropic SDK · python-dotenv

## Autor

Kin Orozco Takamura · Estudiante de DAW (Ferrol, España)