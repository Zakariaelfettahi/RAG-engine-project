import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import CharacterTextSplitter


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


def main():
    # Load Documents
    load_docs(path="documents")


if __name__ == "__main__":
    main()
