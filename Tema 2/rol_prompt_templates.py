'''
Metodo utilizando para optimizar multiples roles 
Luis Pablo López Iracheta
28 / 12 / 2026
'''

# Importamos librerias de LangChain
# ChatPromptTemplate: plantilla de chat que agrupa varios mensajes, cada uno con su rol
# SystemMessagePromptTemplate: plantilla del mensaje de sistema, define el rol y las reglas del modelo
# HumanMessagePromptTemplate: plantilla del mensaje del usuario, contiene su pregunta o instrucción
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# Plantilla generica para evitar repetir la misma indicación
plantilla_sistema = SystemMessagePromptTemplate.from_template("" \
"Eres un {rol} especializado en {especialidad}. Responde de manera {tono}"
)

# Idnicamos como se va enviar el mensaje
plantilla_humano = HumanMessagePromptTemplate.from_template("" \
"Mi pregunta sobre {tema} es: {pregunta}"
)

# Agrupamos las pantillas
chat_prompt = ChatPromptTemplate.from_messages([
    plantilla_sistema,
    plantilla_humano
])


mensajes = chat_prompt.format_messages(
    rol="nutricionsita",
    especialidad="dieta vegana",
    tono = "profecional pero accesible",
    tema = "proteina vegana",
    pregunta = "¿Cual son las mejores fuentes de proteinas veganas para atletas"
)

for m in mensajes:
    print(m.content)