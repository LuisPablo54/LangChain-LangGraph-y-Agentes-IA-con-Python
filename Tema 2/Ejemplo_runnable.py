'''
Ejercicio utilizando LCEL basico
Luis Pablo López Iracheta
20/12/2026
'''

from dotenv import load_dotenv
load_dotenv()

# Permite crear cualquier función de python 
# a uno ejecutable con LangChain
from langchain_core.runnables import RunnableLambda 


# Funciones de pruebas
def duplicar_texto(texto):
    return [texto] * 2

paso1 = RunnableLambda(lambda x:f"Numero {x}")

paso2 = RunnableLambda(duplicar_texto)


# Cadena de acciones
cadena = paso1 | paso2


# Invovamos
resultado = cadena.invoke(54)
print(resultado)