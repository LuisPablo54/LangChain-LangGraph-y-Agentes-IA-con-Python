'''
Salida estructurada: el modelo de IA responde directamente con un objeto
Pydantic, en lugar de texto libre
'''

from dotenv import load_dotenv
load_dotenv()

from langchain_anthropic import ChatAnthropic
from pydantic import BaseModel, Field


# Modelo con la forma que debe tener la respuesta
# Las descripciones le indican al LLM qué poner en cada campo
class AnalisisTexto(BaseModel):
    '''Valores que mi MLL va a generar'''
    resumen : str = Field(description="Resumen breve del texto")
    sentimiento : str = Field(description="Sentimiento del texto (Positivo, neutro, negativo)")


llm = ChatAnthropic(
    model_name="claude-haiku-5-5", 
    timeout=None, 
    stop=None
    )

# El modelo ahora devuelve un objeto estructurado del texto
llm_estructurado = llm.with_structured_output(AnalisisTexto)

texto = "¡Me encanta este producto! Funciona perfectamente y llegó muy rápido."

resultado = llm_estructurado.invoke(f"Analiza el siguiente texto: {texto}")

print(resultado)
print("="*50)
print(resultado.model_dump_json())
