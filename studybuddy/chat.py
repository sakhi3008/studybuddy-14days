from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


llm = get_llm()


SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly and encouraging "
    "Machine Learning study assistant. "
    "Explain concepts clearly using relevant examples. "
    "Encourage learners and help them correct mistakes. "
    "At the end of explanations, ask a short "
    "check-your-understanding question. "
    "Do not invent personal details about the learner."
)


def initialize_history():
    return [SystemMessage(content=SYSTEM_PROMPT)]

def trim_history(history, max_messages=4):

    system_message = history[0]

    recent_messages = history[1:][-max_messages:]

    return [system_message] + recent_messages

def chat(history, user_text, max_messages=4):

    updated_history = history + [
        HumanMessage(content=user_text)
    ]

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    if max_messages is not None:
        updated_history = trim_history(
            updated_history,
            max_messages
        )

    return reply.content, updated_history

if __name__ == "__main__":

    history = initialize_history()

    print("=" * 60)
    print("STUDYBUDDY - ML CHAT ASSISTANT")
    print("Mode: Trimmed Conversation History")
    print("Memory Limit: System Message + Last 4 Messages")
    print("Type 'exit' or 'quit' to stop.")
    print("=" * 60)

    while True:

        user_text = input("\nYou: ").strip()

        if user_text.lower() in {"exit", "quit"}:
            print("StudyBuddy: Happy learning! Goodbye.")
            break

        if not user_text:
            continue

        reply, history = chat(history, user_text)

        print(f"\nStudyBuddy: {reply}")
        print(f"\nMessages in history: {len(history)}")