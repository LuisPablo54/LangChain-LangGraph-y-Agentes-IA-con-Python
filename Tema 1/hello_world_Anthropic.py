'''
# Código base para poder conectar con una IA usando LangChain
# Luis Pablo López Iracheta
# 10/12/2026
'''

# Importamos la clase para poder hacer la petición
from langchain_anthropic import ChatAnthropic
# Importamos la API KEY desde env
from dotenv import load_dotenv
load_dotenv()

# Inicializamos el LLM en una variable
llm = ChatAnthropic(model_name="claude-haiku-5-5", timeout=None, stop=None)

# Tarea a que va a responder
pregunta = "¿En que año llegó el ser humano a la Luna por primera vez?"
print("Pregunta es: ", pregunta)


# Hacemos llamar al modelo
respuesta = llm.invoke(pregunta)
print("Respuesta del modelo: ", respuesta.content)