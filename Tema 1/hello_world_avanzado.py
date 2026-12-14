'''
Plantilla de Prompt y uso de cadenas
Luis Pablo López Iracheta
13/12/2026
'''

# Importamos entorno de API KEY
from dotenv import load_dotenv
load_dotenv()


# Librerias necesarias
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate # Para crear la plantilla
from langchain_core.output_parsers import StrOutputParser # Para obtener la respuesta como texto


# Inicializamos el LLM en una variable
modelo_chat = ChatAnthropic(
    model_name="claude-haiku-5-5", 
    timeout=None, 
    stop=None
    )


# Plantilla a llenar con una variable
plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre del usuario: {nombre}\nAsistente:"
)


# Cadena (LCEL): plantilla -> modelo -> texto
chain = plantilla | modelo_chat | StrOutputParser()

nombre = input("¿Cuál es tu nombre?: ")

resultado = chain.invoke({"nombre": nombre})

print(resultado)