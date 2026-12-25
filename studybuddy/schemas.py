from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A concise one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="Machine Learning topic")
    cards: list[Flashcard] = Field(
        description="Exactly five flashcards",
        min_length=5,
        max_length=5
    )

class QuizQuestion(BaseModel):

    question: str = Field(
        description="A multiple-choice question"
    )

    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )

    correct_index: int = Field(
        description="Zero-based index of the correct option",
        ge=0,
        le=3
    )


class QuizSet(BaseModel):

    topic: str = Field(
        description="Machine Learning topic"
    )

    questions: list[QuizQuestion] = Field(
        description="Exactly three multiple-choice questions",
        min_length=3,
        max_length=3
    )