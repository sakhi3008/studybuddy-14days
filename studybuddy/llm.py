from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from the .env file
load_dotenv()


def get_llm(temperature=0.3):
    """Initialize and return the language model."""

    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=1024
    )


# Test the language model
if __name__ == "__main__":

    llm = get_llm()

    response = llm.invoke([
        ("system", "You are a patient Machine Learning teacher."),
        ("human", "Explain Machine Learning in three simple sentences.")
    ])

    print(response.content)