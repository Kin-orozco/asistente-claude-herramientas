from anthropic import Anthropic
from dotenv import load_dotenv
import anthropic

load_dotenv(override=True)
cliente = Anthropic()

SALDOS = {"ana": 150.5, "luis": 80, "alex": 650, "alberto": 15}

def consultar_saldo(usuario: str) -> int | float:
    usuario = usuario.strip().lower()
    return SALDOS.get(usuario, 0)

herramientas = [
    {
        "name": "consultar_saldo",
        "description": "Consulta el saldo disponible de cada usuario.",
        "input_schema": {
            "type": "object",
            "properties": {
                "usuario": {
                    "type": "string",
                    "description": "Nombre del usuario en minúsculas."
                }
            },
            "required": ["usuario"]
        }
    }
]

messages = []

while True:

    user_prompt = input("Tú: ").strip()

    if user_prompt.lower() == "salir":
        print("Adiós!...")
        break
    if user_prompt.lower() == "/reset":
        messages.clear()
        print("Historial reiniciado")
        continue
    if not user_prompt:
        continue

    messages.append({"role": "user", "content": user_prompt})

    try:
        while True:
            with cliente.messages.stream(
                model="claude-haiku-4-5",
                max_tokens=400,
                tools=herramientas, #type:ignore
                messages=messages
            ) as stream:
                print("Claude: ", end="")
                for texto in stream.text_stream:
                    print(texto, end="", flush=True)

            fm = stream.get_final_message()
            messages.append({"role": "assistant", "content": fm.content})
            
            if fm.stop_reason == "tool_use":
                resultados = []

                for item in fm.content:
                    if item.type == "tool_use":
                        if item.name == "consultar_saldo":
                            saldo = consultar_saldo(**item.input)  #type:ignore
                            resultados.append({"type": "tool_result", "tool_use_id": item.id, "content": str(saldo)})
                        else:
                            resultados.append({"type": "tool_result", "tool_use_id": item.id, "content": "Herramienta desconocida"})

                messages.append({"role": "user", "content": resultados})
            else:
                break

    except anthropic.APIError as e:
        print(f"Error de comunicación con el servidor: {e}")
        messages.pop()
        continue


