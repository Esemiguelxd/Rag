from src.file_processor import chunk_pdfs
from src.chroma_db import save_to_chroma_db

from langchain_core.prompts import ChatPromptTemplate

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama

# Procesa y divide los documentos PDF en fragmentos
processed_documents = chunk_pdfs()

# Modelo de embeddings multilenguaje gratuito
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# Guarda los fragmentos procesados en la base de datos vectorial ChromaDB
db = save_to_chroma_db(processed_documents, embedding_model)

# Pregunta de ejemplo para consultar la información
query = "Cuales son los materiales que se utilizaran en este prototipo y cuales son sus caracteristicas principales?"

# Busca los fragmentos más similares a la pregunta
docs = db.similarity_search_with_score(query, k=4)

# Une el contenido encontrado para crear el contexto
context = "\n\n---\n\n".join(
    [doc.page_content for doc, _score in docs]
)

# Plantilla del prompt que se enviará al modelo
PROMPT_TEMPLATE = """
Eres un asistente especializado en analizar documentos PDF.

Debes responder utilizando únicamente la información proporcionada en el contexto.

CONTEXTO:
{context}

PREGUNTA:
{question}

INSTRUCCIONES:
- Responde en el mismo idioma de la pregunta.
- Da respuestas amplias, detalladas y bien explicadas.
- Explica los conceptos importantes paso a paso cuando sea posible.
- Si el contexto contiene listas o procesos, descríbelos completos.
- No inventes información.
- Si la información no existe en el contexto, indícalo claramente.
- Usa párrafos claros y organizados.
- Intenta que la respuesta sea lo más útil y educativa posible.
"""

# Crea el prompt usando el contexto y la pregunta
prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

prompt = prompt_template.format(
    context=context,
    question=query
)

# Inicializa el modelo local de Ollama con Llama 3
model = ChatOllama(model="llama3")

# Genera la respuesta utilizando el modelo
response = model.invoke(prompt)

# Muestra la respuesta final en consola
print("\n===== RESPUESTA =====\n")
print(response.content)