import time

from studybuddy.llm import get_llm


# Models to compare
models = {
    "Groq GPT-OSS 120B": {
        "provider": "groq",
        "model": "openai/gpt-oss-120b"
    },
    "Groq GPT-OSS 20B": {
        "provider": "groq",
        "model": "openai/gpt-oss-20b"
    },
    "Ollama Llama 3.2 1B": {
        "provider": "ollama",
        "model": "llama3.2:1b"
    }
}


# Same questions for every model
questions = [
    "What is Machine Learning? Explain in three simple sentences.",

    "What is the difference between supervised and unsupervised learning?",

    "A machine learning model achieves 98% training accuracy and 64% test accuracy. What could be the problem and how would you solve it?"
]


results = []

for name, config in models.items():

    print("\n" + "=" * 60)
    print(f"MODEL: {name}")
    print("=" * 60)

    llm = get_llm(
        provider=config["provider"],
        model=config["model"],
        temperature=0.3
    )

    for index, question in enumerate(questions, start=1):

        print(f"\nQuestion {index}: {question}")

        try:
            start = time.perf_counter()

            response = llm.invoke([
                ("system", "You are a Machine Learning teacher. Provide concise, accurate and beginner-friendly answers."),
                ("human", question)
            ])

            elapsed = time.perf_counter() - start

            print(f"\nResponse:\n{response.content}")
            print(f"\nResponse Time: {elapsed:.2f} seconds")

            results.append({
                "model": name,
                "question": index,
                "time": elapsed
            })

        except Exception as error:
            print(f"Error: {error}")


# Display summary
print("\n" + "=" * 60)
print("MODEL PERFORMANCE SUMMARY")
print("=" * 60)

for name in models:

    times = [
        result["time"]
        for result in results
        if result["model"] == name
    ]

    if times:
        average = sum(times) / len(times)

        print(
            f"{name}: "
            f"{average:.2f} seconds (average)"
        )