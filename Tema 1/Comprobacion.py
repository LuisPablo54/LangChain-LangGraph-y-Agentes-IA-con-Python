from dotenv import load_dotenv, find_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(find_dotenv())  # debe ir antes de crear el modelo

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

respuesta = llm.invoke("Hola, ¿quién eres?")
print(respuesta.content)