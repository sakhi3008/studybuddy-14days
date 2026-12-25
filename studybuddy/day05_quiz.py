from studybuddy.chains import make_quiz


def run_quiz(topic: str):

    quiz = make_quiz(topic)
    score = 0

    # Validate generated quiz
    for question in quiz.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have four options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index.")

    print("=" * 60)
    print("STUDYBUDDY - INTERACTIVE ML QUIZ")
    print("=" * 60)

    print(f"\nTopic: {quiz.topic}")
    print(f"Total Questions: {len(quiz.questions)}")
    print("Choose an answer between 1 and 4.")

    for i, question in enumerate(quiz.questions, start=1):

        print(f"\nQuestion {i}: {question.question}")
        print("-" * 50)

        for j, option in enumerate(question.options, start=1):
            print(f"{j}. {option}")

        # Validate user input
        while True:
            answer = input("\nYour answer (1-4): ").strip()

            if answer in {"1", "2", "3", "4"}:
                selected_index = int(answer) - 1
                break

            print("Invalid input. Enter a number between 1 and 4.")

        # Check answer
        if selected_index == question.correct_index:
            print("Correct!")
            score += 1

        else:
            print("Incorrect!")

            correct_answer = question.options[
                question.correct_index
            ]

            print(f"Correct answer: {correct_answer}")

    # Calculate final score
    total = len(quiz.questions)
    percentage = (score / total) * 100

    print("\n" + "=" * 60)
    print("QUIZ RESULTS")
    print("=" * 60)

    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Correct Answers: {score}")
    print(f"Incorrect Answers: {total - score}")

    print("=" * 60)


if __name__ == "__main__":

    topic = input(
        "Enter a Machine Learning topic: "
    ).strip()

    if not topic:
        topic = "Introduction to Machine Learning"

    run_quiz(topic)