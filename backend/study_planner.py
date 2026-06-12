
from langchain_openai import ChatOpenAI

def create_study_plan(exam_date, hours):

    llm = ChatOpenAI(
        model="gpt-4o-mini"
    )

    prompt = f"""
    Create a study plan.

    Exam Date:
    {exam_date}

    Study Hours Per Day:
    {hours}

    Generate a day-by-day preparation schedule.
    """

    response = llm.invoke(prompt)

    return response.content