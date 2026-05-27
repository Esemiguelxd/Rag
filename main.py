from src.file_processor import chunk_pdfs
from src.chroma_db import save_to_chroma_db

from langchain_core.prompts import ChatPromptTemplate

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama

# Process the documents
processed_documents = chunk_pdfs()

# Free local embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Save documents into ChromaDB
db = save_to_chroma_db(processed_documents, embedding_model)

# Example query
query = "what are the factors of the soil?"

# Search similar documents
docs = db.similarity_search_with_score(query, k=3)

# Build context
context = "\n\n---\n\n".join(
    [doc.page_content for doc, _score in docs]
)

# Prompt template
PROMPT_TEMPLATE = """
You have to answer the following question based on the given context:

{context}

Answer this question:
{question}

Provide a detailed answer.
Do not include irrelevant information.
"""

# Create prompt
prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

prompt = prompt_template.format(
    context=context,
    question=query
)

# Local LLM using Ollama
model = ChatOllama(model="llama3")

# Generate response
response = model.predict(prompt)

# Print result
print("\n===== RESPONSE =====\n")
print(response)