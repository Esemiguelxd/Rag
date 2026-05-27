import os
import shutil
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# Carpeta donde se almacenará la base de datos vectorial
CHROMA_PATH = 'chroma'

def save_to_chroma_db(chunks: list[Document], embedding_model) -> Chroma:

    # Elimina la base de datos anterior para evitar duplicados
    if os.path.exists(CHROMA_PATH):
        try:
            shutil.rmtree(CHROMA_PATH)
        except Exception as e:
            print(f"Error removing Chroma database: {e}")

    # Crea la base de datos Chroma usando los chunks y embeddings
    db = Chroma.from_documents(
        chunks,
        persist_directory=CHROMA_PATH,
        embedding=embedding_model
    )

    # Guarda la base de datos localmente
    print(f"Saved chunks to {CHROMA_PATH}")

    return db