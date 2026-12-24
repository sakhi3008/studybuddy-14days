from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm


# Initialize the language model
llm = get_llm()


# ===================================
# CHAIN 1: Topic Explanation
# ===================================

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Machine Learning teacher. "
        "Explain topics to a {level} learner in under 120 words."
    ),
    (
        "human",
        "Explain {topic} with a relevant example."
    )
])

explain_chain = explain_prompt | llm | StrOutputParser()


# ===================================
# CHAIN 2: Revision Points
# ===================================

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Convert the provided "
        "explanation into exactly three concise revision "
        "bullet points. Preserve the intended learning level."
    ),
    (
        "human",
        "Explanation:\n{text}"
    )
])


# ===================================
# STUDY CHAIN: Combined Workflow
# ===================================

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# ===================================
# BATCH PROCESSING
# ===================================

if __name__ == "__main__":

    topics = [
        {
            "level": "school",
            "topic": "Introduction to Machine Learning"
        },
        {
            "level": "college",
            "topic": "Model Evaluation and Cross-Validation"
        },
        {
            "level": "professional",
            "topic": "Gradient Boosting"
        }
    ]

    results = study_chain.batch(
        topics,
        config={"max_concurrency": 1}
    )

    for item, result in zip(topics, results):

        print("\n" + "=" * 60)
        print(f"TOPIC: {item['topic']}")
        print(f"LEVEL: {item['level'].upper()}")
        print("=" * 60)

        print(result)