from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"}
)

vectorstore = Chroma(
    collection_name="competitor_intel",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)


def add_to_store(url: str, content: str):
    chunks = text_splitter.split_text(content)
    metadatas = [{"url": url, "chunk_index": i} for i in range(len(chunks))]
    vectorstore.add_texts(texts=chunks, metadatas=metadatas)
    print(f"[VectorStore] Stored {len(chunks)} chunks from {url}")


def query_store(query: str, k: int = 6):
    return vectorstore.similarity_search(query, k=k)


def get_vectorstore():
    return vectorstore