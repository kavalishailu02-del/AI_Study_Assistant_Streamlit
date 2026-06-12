
from langchain_openai import ChatOpenAI

def generate_summary(text):

    llm = ChatOpenAI(
        model="gpt-4o-mini"
    )

    prompt = f"""
    Create a concise study summary.

    Text:
    {text}
    """

    response = llm.invoke(prompt)

    return response.content