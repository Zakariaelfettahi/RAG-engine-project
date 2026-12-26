# Testing LLM (tiny model) with RAG vs without our RAG

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama

embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embedding_model)
llm = ChatOllama(model="qwen2.5:0.5b", temperature=0)

query = input("Enter Question: ")


print("\n _______WITHOUT RAG_____")
print(llm.invoke(query).content)


docs = vectorstore.similarity_search(query, k=3)
context = "\n\n".join(doc.page_content for doc in docs)
prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the provided documents."

Context:
{context}

Question: {query}
Answer:"""

print("\n____WITH RAG____")
print(llm.invoke(prompt).content)
