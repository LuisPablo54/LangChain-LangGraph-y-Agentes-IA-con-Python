'''
Proyecto de chatbot basico
Luis Pablo López Iracheta
14/12/2026
'''

# Importamos API KEY del entorno
from dotenv import load_dotenv
load_dotenv()

# Librerias de IA
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
import streamlit as st

'''
Tipos de mensajes en LangChain:

- SystemMessage: Instrucciones del sistema. Define el comportamiento, rol,
  tono o reglas que debe seguir el modelo durante toda la conversación
  (ej. "Eres un asistente útil que responde en español"). Normalmente va
  al inicio de la lista de mensajes.

- HumanMessage: Mensaje escrito por el usuario. Representa las preguntas
  o entradas que la persona le envía al modelo.

- AIMessage: Respuesta generada por el modelo (la IA). Se guarda en el
  historial para que el modelo tenga contexto de lo que ya respondió y
  pueda mantener una conversación coherente.
'''

