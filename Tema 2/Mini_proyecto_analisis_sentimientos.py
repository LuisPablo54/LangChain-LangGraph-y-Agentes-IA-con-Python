'''
Mini proyecto de análisis de sentimientos
Luis Pablo López Iracheta
20/12/2026
'''

# Importamos el entorno
from dotenv import load_dotenv
load_dotenv()

# Importamos LangChain
from langchain_anthropic import ChatAnthropic # Claude
from langchain_core.runnables import RunnableLambda, RunnableParallel
import json


# Configuramos el modelo
llm = ChatAnthropic(
    model_name="claude-haiku-5-5",
    timeout=None,
    stop=None,
)

# FUNCIONES
# Limpiar el texto que se manda
def procesamiento_texto(texto):
    # Se verifica que no este vacio primero
    if not texto:
        return ""
    
    texto_limpio = texto.strip()
    texto_limitado = texto_limpio[:500]  # Limitamos a 500 caracteres
    # Regresamos el texto limpio y limitado a 500 caracteres
    return texto_limitado

procesamiento = RunnableLambda(procesamiento_texto)

def generar_resumen(texto):
    prompt = f"Resume en una sola oración de no más de 500 palabras: {texto}"
    respuesta = llm.invoke(prompt)

    return respuesta.text

# Alternativa paralela de generar resumen
rama_resumen = RunnableLambda(generar_resumen)

# ANALIZADOR DE sentimiento CON JSON
# Prompt para el analisis
def analizador_sentimiento(texto):
    prompt = f'''Analiza el sentimiento de este texto y responde UNICAMENTE en el 
    formato JSON valido:
    {{"sentimiento": "positivo|negativo|neutro",
    "razon" : "justificación breve"}}

    Texto: {texto}'''

    responder = llm.invoke(prompt)
    contenido = responder.text.strip()
    # Quitamos las marcas ```json ... ``` si el modelo las agrega
    if contenido.startswith("```"):
        contenido = contenido.strip("`").removeprefix("json").strip()
    try:
        return json.loads(contenido)
    except json.JSONDecodeError:
        return {"sentimiento" : "neutro", "razon" : "Error en análisis"}

# Alternativa paralela
rama_sentimiento = RunnableLambda(analizador_sentimiento)

# Fusión del analisis
def fusion_resultado(data):
    return{
        "resumen" : data["resumen"],
        "sentimiento" : data["sentimiento_data"].get("sentimiento", "neutro"),
        "razon": data["sentimiento_data"].get("razon", "")
    }

# Alternativa paralela
fusion = RunnableLambda(fusion_resultado)


# Indicamos que esta cadena, tiene funciones que se pueden paralelizar
analisis_paralelo = RunnableParallel({
    "resumen": rama_resumen,
    "sentimiento_data" : rama_sentimiento
})

# Cadena completa
cadena = procesamiento | analisis_paralelo | fusion

textos_prueba = [
    "¡Me encanta este producto! Funciona perfectamente y llegó muy rápido.",
    "El servicio al cliente fue terrible, nadie me ayudó con mi problema.",
    "El clima está nublado hoy, probablemente llueva más tarde."
]

for texto in textos_prueba:
    resultado = cadena.invoke(texto)
    print(f"Texto : {texto}")
    print(f"\nResultado: {resultado}")
    print("-" * 20)