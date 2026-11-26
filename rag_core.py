from pathlib import Path

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


KNOWLEDGE_BASE = Path(__file__).parent / "knowledge_base"
CHUNK_SIZE = 900
CHUNK_OVERLAP = 120
TOP_K = 4
EMBED_MODEL = "gemini-embedding-2-preview"


def load_documents(directory: Path = KNOWLEDGE_BASE) -> list[Document]:
    """Read the Markdown knowledge-base files and attach their filenames as source metadata."""
    paths = sorted(directory.glob("*.md"))
    documents = [
        Document(
            page_content=path.read_text(encoding="utf-8").strip(),
            metadata={"source": path.name},
        )
        for path in paths
    ]
    documents = [document for document in documents if document.page_content]
    if not documents:
        raise ValueError(f"No readable Markdown documents found in {directory}.")
    return documents


def build_vector_store(api_key: str, directory: Path = KNOWLEDGE_BASE) -> InMemoryVectorStore:
    """Split the knowledge base, embed its chunks, and create an in-memory vector store."""
    if not api_key or not api_key.strip():
        raise ValueError("A Gemini API key is required to index the course documents.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=True,
    )
    chunks = splitter.split_documents(load_documents(directory))
    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBED_MODEL,
        google_api_key=api_key.strip(),
    )
    store = InMemoryVectorStore(embedding=embeddings)
    store.add_documents(chunks)
    return store
