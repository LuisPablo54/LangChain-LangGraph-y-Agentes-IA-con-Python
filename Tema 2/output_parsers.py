'''
Metodo para organizar las salidas de los datos y su formato, garantizando
que los datos sean consistentes

Luis Pablo López Iracheta
29 / 12 / 2026
'''

# Importamos la libreria Pydantic que hace comprobación de datos
from pydantic import BaseModel


# Modelo para validar y convertir los datos
class Usuario(BaseModel):
    id: int
    nombre : str
    activo : bool = True

# Datos malos de prueba
data = {"id" : "123", "nombre" : "Luis"}

# Procesamos los datos con la plantilla
usuario_pr = Usuario(**data)

print(usuario_pr)

'''
Se puede otros formatos como:
Json:
print(usuario_pr.model_dump_json())
'''