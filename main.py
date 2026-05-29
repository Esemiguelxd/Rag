from src.file_processor import chunk_pdfs
from src.chroma_db import save_to_chroma_db

from langchain_core.prompts import ChatPromptTemplate

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama


# =========================
# CARGA Y PROCESAMIENTO
# =========================

# Procesa los documentos PDF y los divide en fragmentos
processed_documents = chunk_pdfs()

# Modelo de embeddings multilenguaje gratuito
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# Guarda los fragmentos en ChromaDB
db = save_to_chroma_db(
    processed_documents,
    embedding_model
)

# Inicializa el modelo local de Ollama
model = ChatOllama(model="llama3")


# =========================
# PLANTILLA DEL PROMPT
# =========================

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
- Explica conceptos importantes paso a paso.
- Si el contexto contiene listas o procesos, descríbelos completos.
- No inventes información.
- Si la información no existe en el contexto, indícalo claramente.
- Usa párrafos claros y organizados.
- Intenta que la respuesta sea educativa y útil.
"""

# Crea la plantilla del prompt
prompt_template = ChatPromptTemplate.from_template(
    PROMPT_TEMPLATE
)


# =========================
# FUNCIÓN PRINCIPAL
# =========================

def ask_question(query):

    # Busca los fragmentos más similares
    docs = db.similarity_search_with_score(
        query,
        k=4
    )

    # Une el contenido encontrado
    context = "\n\n---\n\n".join(
        [doc.page_content for doc, _score in docs]
    )

    # Genera el prompt final
    prompt = prompt_template.format(
        context=context,
        question=query
    )

    # Genera la respuesta usando Llama 3
    response = model.invoke(prompt)

    # Retorna únicamente el texto
    return response.content


# =========================
# PRUEBA EN CONSOLA
# =========================

if __name__ == "__main__":

    query = input("Haz una pregunta: ")

    response = ask_question(query)

    print("\n===== RESPUESTA =====\n")
    print(response)