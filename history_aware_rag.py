# With no history aware rag, follow up questions are not understood
# With history aware rag, the follow up question is reformulated

from langchain_chroma import Chroma
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama

embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embedding_model)
llm = ChatOllama(model="qwen2.5:0.5b", temperature=0)

chat_history = []


def contextualize_question(question: str, history: list) -> str:
    if not history:
        return question

    messages = [
        SystemMessage(
            content=(
                "Given the chat history and the latest user question, rewrite the "
                "question into a clear standalone question that can be understood "
                "without the chat history. Do NOT answer it—only return the "
                "rewritten question."
            )
        ),
        *history,
        HumanMessage(content=f"Latest question: {question}"),
    ]
    return llm.invoke(messages).content.strip()


def ask(question: str) -> str:
    standalone_query = contextualize_question(question, chat_history)
    if standalone_query != question:
        print(f"[Search query]: {standalone_query}")

    docs = vectorstore.similarity_search(standalone_query, k=3)
    context = "\n\n".join(doc.page_content for doc in docs)

    messages = [
        SystemMessage(
            content=(
                "Use the context to answer the question, If the answer is not in the context say I dont know"
                f"Context:\n{context}"
            )
        ),
        *chat_history,
        HumanMessage(content=question),
    ]
    answer = llm.invoke(messages).content.strip()

    chat_history.append(HumanMessage(content=question))
    chat_history.append(AIMessage(content=answer))

    return answer


def main():
    while True:
        question = input("Enter Question: ").strip()
        answer = ask(question)
        print(f"AI: {answer}\n")


if __name__ == "__main__":
    main()
