'''
Código modificado para utilizar la IA de Google
Luis Pablo López Iracheta
13/12/2026
'''
# Importamos la API KEY antes de cargar el modelo
# De esta manera se configura adecuadamente
from dotenv import load_dotenv
load_dotenv()

# Importamos la libreria para poder hacer la petición
from langchain_google_genai import ChatGoogleGenerativeAI



# Inciamos el LLM como variable
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
    )

# Tarea a que va a responder
pregunta = "¿En que año llegó el ser humano a la Luna por primera vez?"
print("Pregunta es: ", pregunta)


# Hacemos llamar al modelo
respuesta = llm.invoke(pregunta)
print("Respuesta del modelo: ", respuesta.text) # text para que solo devuelva texto

'''
Otra versiones de modelos:

El más capaz oara casos complejos
gemini-4-hydrogen

El equilibrio 
gemini-3.8-flash

El más eficiente para respuestas rápidas
gemini-3.1-flash-lite

Variantes Flash, Flash-Lite y Pro de la serie 3
para balance entre velocidad, costo y razonamiento.

'''