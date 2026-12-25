from studybuddy.chains import make_flashcards


if __name__ == "__main__":

    topic = "Introduction to Machine Learning"

    result = make_flashcards(topic)

    print("=" * 60)
    print("STUDYBUDDY - FLASHCARD GENERATOR")
    print("=" * 60)

    print(f"\nTopic: {result.topic}")
    print(f"Total Flashcards: {len(result.cards)}")

    for i, card in enumerate(result.cards, start=1):

        print(f"\nFlashcard {i}")
        print("-" * 40)
        print(f"Q: {card.question}")
        print(f"A: {card.answer}")

    print("\n" + "=" * 60)
    print("Flashcard generation completed.")