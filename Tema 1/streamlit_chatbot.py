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

# Configuración inicial de la pagina web con streamlit
st.set_page_config(page_title="Chatbot Básico", page_icon="🤖")
st.title("Chatbot básico con LangChain")
st.markdown("Este es un chatbot de ejemplo")

# Configuramos el modelo
chat_model = ChatAnthropic(
    model_name="claude-haiku-5-5",
    timeout=None,
    stop=None,
    temperature=0.5
)


# Inicializar el historial de mensajes con las instrucciones del sistema
if "mensajes" not in st.session_state:
    st.session_state.mensajes = [
        SystemMessage(content="Eres un asistente útil que responde en español")
    ]

# Botón para empezar una conversación nueva
if st.button("Nueva conversación"):
    st.session_state.mensajes = st.session_state.mensajes[:1]
    st.rerun()


# Mostrar mensajes previos
for msg in st.session_state.mensajes:

    if isinstance(msg, SystemMessage):
        # No se muestra el mensaje
        continue

    # Separamos si es la IA o el usuario
    role = "assistant" if isinstance(msg, AIMessage) else "user"

    with st.chat_message(role):
        st.markdown(msg.content)


# Cuadro de entrada de texto del usuario
pregunta_usuario = st.chat_input("Escribe tu mensaje...")

if pregunta_usuario:
    # Mostramos la pregunta en pantalla y la guardamos en el historial
    with st.chat_message("user"):
        st.markdown(pregunta_usuario)
    st.session_state.mensajes.append(HumanMessage(content=pregunta_usuario))

    # Enviamos todo el historial al modelo y mostramos la respuesta
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            respuesta = chat_model.invoke(st.session_state.mensajes)
        st.markdown(respuesta.content)

    # Guardamos la respuesta en el historial
    st.session_state.mensajes.append(respuesta)
