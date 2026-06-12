
from langchain_openai import ChatOpenAI

def generate_quiz(text):

    llm = ChatOpenAI(
        model="gpt-4o-mini"
    )

    prompt = f"""
    Create 10 multiple-choice questions.

    Text:
    {text}

    Format:

    Question
    A)
    B)
    C)
    D)

    Correct Answer:
    """

    response = llm.invoke(prompt)

    return response.content