import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_docs(path="documents"):
    print("Loading documents ...")

    if not os.path.exists(path):
        raise FileNotFoundError("ERROR: Directory not found.")

    loader = DirectoryLoader(
        path=path, glob="*.txt", loader_cls=TextLoader, show_progress=True
    )

    docs = loader.load()

    if not docs:
        raise FileNotFoundError("ERROR: Directory empty.")

    print("Documents Loaded.")
    return docs


def chunk_docs(docs, size=800, overlap=120):
    print("Chunking documents...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
        add_start_index=True,
    )
    chunks = splitter.split_documents(docs)

    print("Documents Chunked.")
    return chunks


def store_embed(chunks, directory="chroma_db"):
    print("Creating and Storing embeddings.")

    embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=directory,
        collection_metadata={"hnsw:space": "cosine"},
    )

    print("Embeddings saved.")
    return vectorstore


def main():
    # Load Documents
    docs = load_docs(path="documents")

    # Chunk Documents
    chunks = chunk_docs(docs)

    # Create and Store vector
    store_embed(chunks)


if __name__ == "__main__":
    main()
