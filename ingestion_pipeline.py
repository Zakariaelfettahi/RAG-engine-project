import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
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
        chunk_size=800,
        chunk_overlap=150,
        add_start_index=True,
    )
    chunks = splitter.split_documents(docs)

    print("Documents Chunked.")
    return chunks


def main():
    # Load Documents
    docs = load_docs(path="documents")

    # Chunk Documents
    chunks = chunk_docs(docs)


if __name__ == "__main__":
    main()
