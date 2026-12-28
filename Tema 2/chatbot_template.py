'''
Tarea: Mejorar el chatbot con ChatPromptTemplate 
Luis Pablo López Iracheta
27 / 12 / 2026
'''

# Importamos la API KEY del entorno
from dotenv import load_dotenv
load_dotenv()

# Libreias de Langchain
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import streamlit as st


# Configuración inicial de la pagina web
st.set_page_config(page_title="Chatbot Mejorado", page_icon="🤖")
st.title("Chatbot Mejorado con LangChain")
st.markdown("Este es un chatbot de ejemplo")

# Personalizamos para Hacer el mensaje del sistema configurable desde el sidebar.

with st.sidebar:
    st.header("Configuración")
    # Los modelos Claude 5 no aceptan temperature; se regula el esfuerzo de razonamiento
    esfuerzo_select = st.selectbox("Esfuerzo", ["low", "medium", "high"], index=1)
    model_name_select = st.selectbox("Modelo", ["claude-haiku-5-5", "claude-sonnet-5-6", "claude-opus-5-6"])

    # Template dinámico basado en personalidad
    system_messages = {
        "Útil y amigable": "Eres un asistente útil y amigable llamado ChatBot Pro. Responde de manera clara y concisa.",
        "Profesional y formal": "Eres un asistente profesional y formal. Proporciona respuestas precisas y bien estructuradas.",
        "Casual y relajado": "Eres un asistente casual y relajado. Habla de forma natural y amigable, como un buen amigo.",
        "Experto técnico": "Eres un asistente experto técnico. Proporciona respuestas detalladas con precisión técnica.",
        "Creativo y divertido": "Eres un asistente creativo y divertido. Usa analogías, ejemplos creativos y mantén un tono alegre."
    }

    # Personalidad configurable (las opciones salen del diccionario)
    personalidad = st.selectbox("Personalidad de la IA", list(system_messages))

    # Recreamos el modelo
    chat_model = ChatAnthropic(
        model_name=model_name_select, 
        timeout=None,
        stop=None,
        effort=esfuerzo_select,
        max_tokens=16000,
        )

    chat_prompt = ChatPromptTemplate.from_messages([
        ("system", system_messages[personalidad]),
        MessagesPlaceholder("historial"),
        ("human", "{mensaje}")
    ])

    cadena = chat_prompt | chat_model

# Inicializar el historial de mensajes en session_state
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []
 
# Renderizar historial existente
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        continue  # no mostrar mensajes del sistema al usuario
    
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)
 
if st.button("🗑️ Nueva conversación"):
    st.session_state.mensajes = []
    st.rerun()
 
# Input de usuario
pregunta = st.chat_input("Escribe tu mensaje:")
 
if pregunta:
    # Mostrar y almacenar mensaje del usuario
    with st.chat_message("user"):
        st.markdown(pregunta)
    
    # Últimos 10 mensajes como historial (conservan su rol)
    historial = st.session_state.mensajes[-10:]
    
    # Generar y mostrar respuesta del asistente
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""
 
            # Streaming de la respuesta con ChatPromptTemplate
            for chunk in cadena.stream({"mensaje": pregunta, "historial": historial}):
                full_response += chunk.text
                response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
        
        # Almacenar mensajes en el historial
        st.session_state.mensajes.append(HumanMessage(content=pregunta))
        st.session_state.mensajes.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verifica que tu API Key de Anthropic esté configurada correctamente.")