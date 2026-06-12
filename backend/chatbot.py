
from langchain_openai import ChatOpenAI
from backend.vector_store import load_vector_store

def ask_question(question):

    db = load_vector_store()

    docs = db.similarity_search(
        question,
        k=3
    )

    context = ""

    for doc in docs:
        context += doc.page_content + "\n"

    prompt = f"""
    Answer the question using the study notes.

    Context:
    {context}

    Question:
    {question}
    """

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    response = llm.invoke(prompt)

    return response.content