from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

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


# Day 05 - Flashcard Generation

flashcard_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Machine Learning teacher. "
        "Generate exactly five accurate flashcards for a beginner. "
        "Keep the questions clear and the answers concise."
    ),
    (
        "human",
        "Create five flashcards about {topic}."
    )
])


def make_flashcards(topic: str) -> FlashcardSet:
    structured_llm = llm.with_structured_output(FlashcardSet)

    flashcard_chain = flashcard_prompt | structured_llm

    return flashcard_chain.invoke({"topic": topic})


# Day 05 - Quiz Generation

quiz_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a Machine Learning teacher. "
        "Generate exactly three beginner-level MCQs. "
        "Each question must have four distinct answer options "
        "and exactly one factually correct answer. "
        "Return the correct answer index using zero-based indexing."
    ),
    (
        "human",
        "Create a quiz about {topic}."
    )
])


def make_quiz(topic: str) -> QuizSet:

    structured_llm = llm.with_structured_output(
    QuizSet,
    method="json_schema"
)

    quiz_chain = quiz_prompt | structured_llm

    return quiz_chain.invoke({"topic": topic})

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