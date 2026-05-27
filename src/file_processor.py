from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# Carpeta donde se encuentran los archivos PDF
DOCUMENTS_PATH = 'documents'

def chunk_pdfs() -> list[Document]:

    # Carga automáticamente todos los PDFs de la carpeta
    document_loader = PyPDFDirectoryLoader(DOCUMENTS_PATH)
    documents = document_loader.load()

    # Configuración para dividir el texto en fragmentos
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,  # Tamaño máximo de cada fragmento
        chunk_overlap=100,  # Superposición entre fragmentos para mantener contexto
        length_function=len,
        add_start_index=True,
    )

    # Divide los documentos en chunks para procesarlos mejor
    chunks = text_splitter.split_documents(documents)

    return chunks