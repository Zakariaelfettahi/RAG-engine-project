from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding_model,
)

while True:
    query = input("\n Enter Question: ")
    results = vectorstore.similarity_search_with_score(query, k=5)

    for i, (doc, score) in enumerate(results, start=1):
        print(f"\n--- Result {i} (distance: {score:.4f}) ---")
        print(f"Source: {doc.metadata.get('source')}")
        print(doc.page_content)
