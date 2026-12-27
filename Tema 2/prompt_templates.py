from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import PromptTemplate

# Definimos una plantilla basica
template_basic = "Eres un experto en marketing. Sugiere un eslogan creativo para un producto {producto}" 

prompt = PromptTemplate(
    template = template_basic,
    input_variables = ["producto"]
)


prompt_lleno = prompt.format(producto = "café orgánico")
print(prompt_lleno)

