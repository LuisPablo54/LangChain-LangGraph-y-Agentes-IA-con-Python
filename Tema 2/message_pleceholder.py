'''
Metodo para tener el historial de conversación
Luis Pablo López Iracheta
27 / 12 / 2026
'''


from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente que mantiene el contexto de la conversación"),
    MessagesPlaceholder(variable_name="historial"),
    ("human", "{pregunta_actual}")
])

# Simulación de Historial de conversación
hitorial_conversacion = [
    HumanMessage(content="¿Cuál es la capital de Francia?"),
    AIMessage(content="La capital de Francia es París."),
    HumanMessage(content="¿Cuántos habitantes tiene?"),
    AIMessage(content="París tiene alrededor de 2.1 millones de habitantes, y su área metropolitana supera los 12 millones."),
    HumanMessage(content="¿Qué lugar me recomiendas visitar ahí?"),
    AIMessage(content="Te recomiendo el Museo del Louvre, donde puedes ver obras como la Mona Lisa.")
]


# Comprobamos como funciona
mensajes = chat_prompt.format_messages(
    historial=hitorial_conversacion, # Se le pase el historial
    # Simulamos la preunta
    pregunta_actual = "Puedes decirme algo interesnte de la arquitectura"
)

# Simulamos la salidas
for m in mensajes:
    print(m.content)