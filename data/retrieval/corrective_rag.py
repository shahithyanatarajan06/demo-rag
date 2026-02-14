from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def validate_answer(query, answer):
    prompt = f"""
    Check if the answer is fully supported by retrieved context.
    Query: {query}
    Answer: {answer}
    Respond only YES or NO.
    """

    response = llm.invoke(prompt)
    return "YES" in response.content