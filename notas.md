# Notas del curso

**La idea central:** todo en LangChain son piezas que se conectan con `|`.

```text
plantilla | modelo | parser
```

---

## Tema 1: Primeros pasos

### Conectar con un modelo

```python
from dotenv import load_dotenv
load_dotenv()  # carga la API key del .env, antes de crear el modelo

from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(model_name="claude-haiku-5-5", timeout=None, stop=None)
respuesta = llm.invoke("Hola")
print(respuesta.text)
```

- Cambiar de proveedor es cambiar la clase (`ChatGoogleGenerativeAI`, `ChatOpenAI`). El resto sigue igual.
- La API key va en `.env`, nunca en el código.

### Tipos de mensajes

| Mensaje | Quién habla |
| --- | --- |
| `SystemMessage` | Las reglas: rol, tono, límites |
| `HumanMessage` | El usuario |
| `AIMessage` | El modelo |

### Chatbot con memoria

El modelo no recuerda nada: **hay que enviarle el historial en cada llamada**.

1. Guardar los mensajes en `st.session_state`.
2. Agregar la pregunta del usuario.
3. Enviar la lista completa al modelo.
4. Agregar la respuesta a la lista.

Se ejecuta con `uv run streamlit run "Tema 1/streamlit_chatbot.py"`

---

## Tema 2: Componentes principales

### Cadenas (LCEL)

La salida de un paso es la entrada del siguiente.

| Pieza | Para qué sirve |
| --- | --- |
| `RunnableLambda(funcion)` | Usar una función de Python en la cadena |
| `RunnableParallel({...})` | Ejecutar varias ramas a la vez con la misma entrada |

| Ejecutar con | Cuándo |
| --- | --- |
| `.invoke(x)` | Una entrada |
| `.batch([x, y])` | Varias entradas |
| `.stream(x)` | Mostrar la respuesta poco a poco |

Ejemplo, el análisis de sentimientos:

```text
limpiar texto | (resumen + sentimiento en paralelo) | unir resultados
```

### Plantillas

| Plantilla | Cuándo usarla |
| --- | --- |
| `PromptTemplate` | Un solo texto con variables |
| `ChatPromptTemplate` | Un chat con roles |
| `MessagesPlaceholder` | Insertar el historial dentro del chat |
| `SystemMessagePromptTemplate` y `HumanMessagePromptTemplate` | Reutilizar la plantilla de un rol |

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente útil"),
    MessagesPlaceholder("historial"),
    ("human", "{pregunta}"),
])
```

Para revisar una plantilla sin llamar al modelo: `.format()` o `.format_messages()`.

### Salida estructurada

**Pydantic** define la forma de los datos, los valida y los convierte si puede (`"123"` pasa a `123`). Si no puede, da error.

`with_structured_output` hace que el modelo responda con esa forma:

```python
class Analisis(BaseModel):
    resumen: str = Field(description="Resumen breve")
    sentimiento: str = Field(description="Positivo, neutro o negativo")

resultado = llm.with_structured_output(Analisis).invoke("Analiza: ...")
resultado.sentimiento
```

- La `description` le dice al modelo qué poner en cada campo.
- Es más seguro que pedir JSON en el prompt y leerlo con `json.loads`.

---

## Para no olvidar

- El cuaderno usa imports viejos. En mi versión:
  - `langchain.prompts` ahora es `langchain_core.prompts`
  - `LLMChain` ya no está: se usa `plantilla | llm`
- Recortar el historial (por ejemplo, `mensajes[-10:]`) para no gastar tokens de más.
- `{variable}` es un hueco en la plantilla. Para escribir llaves literales: `{{ }}`.
- `model_dump_json()` lleva paréntesis; sin ellos no devuelve el JSON.

---
