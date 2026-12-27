from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate([
    ("system", "Eres un traductor del español al inglés, muy preciso"),
    ("human", "{texto}")
])

# Se comprueba como funciona la plantilla anterior
mensajes = chat_prompt.format_messages(texto = "Hola mundo, ¿Cómo estás?")

# Se comprueba cada uno de los mensajes en base al rol
for m in mensajes:
    print(f"{type(m)} : {m.content} ")