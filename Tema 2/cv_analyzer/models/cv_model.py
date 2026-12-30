'''
Estructura de resultados por parte del modelo que analiza el CV
Deberá entregar una estructura que contenga:

- Nombre del candidato
- Años de experiencia
- Habilidades
- Educación
- Ajuste al puesto

Entre otras cosas

'''


# Librerias
from pydantic import BaseModel, Field
# from langchain_core.prompts import PromptTemplate, ChatMessagePromptTemplate


# Clase personalizada
class AnalisisCV(BaseModel):
    '''Modelo de datos para el análisis completo del CV'''
    nombre_candidato : str = Field(description="Nombre completo del candidato")
    experiencia_years : int = Field(description="Años de experiencia laboral relevante")
    habilidades_clave : list[str] = Field(description="Lista de hasta 7 habilidades más relevantes del candidato")
    educacion : str = Field(description="Nivel educativo más alto y especialización principal")
    experiencia_relevante: str = Field(description="Resumen de su experiencia más relevante para el puesto")
    fortalezas : list[str] = Field(description="Hasta 5 principales fortalezas del candidato relevantes al puesto")
    areas_mejora : list[str] = Field(description="Hasta 4 áreas donde el candidato podría mejorar")
    porcentaje_ajuste : int = Field(description="Porcentaje de ajuste al puesto (0-100) basado en experiencia, habilidades y formación.", ge=0, le=100)

