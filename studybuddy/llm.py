import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# Load environment variables
load_dotenv()


def get_llm(temperature=0.3, provider=None, model=None, max_tokens=1024):
    """Initialize the selected language model."""

    provider = provider or os.getenv("LLM_PROVIDER", "groq")
    provider = provider.lower().strip()

    if provider == "groq":

        return ChatGroq(
            model=model or os.getenv(
                "GROQ_MODEL", "openai/gpt-oss-20b"
            ),
            temperature=temperature,
            max_tokens=max_tokens
        )

    elif provider == "ollama":

        return ChatOllama(
            model=model or os.getenv(
                "OLLAMA_MODEL", "llama3.2:1b"
            ),
            temperature=temperature,
            num_predict=max_tokens
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")


# Test the selected model
if __name__ == "__main__":

    llm = get_llm()

    print("Provider:", os.getenv("LLM_PROVIDER", "groq"))

    response = llm.invoke([
        ("system", "You are a patient Machine Learning teacher."),
        ("human", "Explain Machine Learning in three simple sentences.")
    ])

    print(response.content)