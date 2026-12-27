import streamlit as st

from studybuddy.chat import chat, initialize_history

from studybuddy.chains import (
    study_chain,
    make_flashcards,
    make_quiz
)


# Page configuration
st.set_page_config(
    page_title="StudyBuddy | ML Study Assistant",
    page_icon="🎓",
    layout="wide"
)
# Custom application styling

st.markdown("""
<style>

/* Main content */
.block-container {
    max-width: 1250px;
    padding-top: 3rem;
    padding-bottom: 5rem;
}

/* Main heading */
h1 {
    color: #F8FAFC !important;
    font-weight: 750 !important;
    letter-spacing: -1px;
}

/* Section headings */
h2, h3 {
    color: #E9D5FF !important;
    font-weight: 650 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #171B2C;
    border-right: 1px solid #30364D;
}

/* Sidebar heading */
[data-testid="stSidebar"] h1 {
    color: #C4B5FD !important;
    font-size: 1.65rem !important;
}

/* Primary buttons */
div.stButton > button[kind="primary"] {
    background: #7545C5 !important;
    color: #FFFFFF !important;
    border: 1px solid #9367DE !important;
    border-radius: 12px !important;
    min-height: 48px;
    transition: all 0.2s ease;
}

/* Primary button text */
div.stButton > button[kind="primary"] p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 650 !important;
}

/* Primary button hover */
div.stButton > button[kind="primary"]:hover {
    background: #6234B0 !important;
    border-color: #C4B5FD !important;
    transform: translateY(-2px);
}

/* Secondary buttons */
div.stButton > button[kind="secondary"] {
    background: #252B42 !important;
    color: #F1F5F9 !important;
    border: 1px solid #525B7C !important;
    border-radius: 12px !important;
    min-height: 46px;
    transition: all 0.2s ease;
}

div.stButton > button[kind="secondary"] p {
    color: #F1F5F9 !important;
    font-weight: 550 !important;
    font-size: 15px !important;
}

/* Secondary button hover */
div.stButton > button[kind="secondary"]:hover {
    background: #383052 !important;
    border-color: #A78BFA !important;
}

/* Keyboard accessibility */
div.stButton > button:focus-visible {
    outline: 3px solid #C4B5FD !important;
    outline-offset: 3px;
}

/* Input fields */
[data-testid="stTextInput"] input {
    color: #F8FAFC !important;
    font-size: 16px !important;
}

/* Widget labels */
[data-testid="stWidgetLabel"] p {
    color: #E2E8F0 !important;
    font-weight: 500 !important;
    font-size: 15px !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
    color: #B5BED5 !important;
    font-size: 14px !important;
}

/* Flashcards */
[data-testid="stExpander"] {
    background-color: #171B2C;
    border: 1px solid #353D58;
    border-radius: 14px;
    margin-bottom: 10px;
}

/* Flashcard questions */
[data-testid="stExpander"] summary p {
    color: #E9D5FF !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #171B2C;
    border: 1px solid #30364D;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 12px;
}

/* Quiz options */
[data-testid="stRadio"] label p {
    color: #E2E8F0 !important;
    font-size: 16px !important;
    line-height: 1.6;
}

/* Selected quiz option indicator */
[data-testid="stRadio"] label:hover {
    background-color: #292440;
    border-radius: 8px;
}

/* Results dashboard */
[data-testid="stMetric"] {
    background-color: #1B2033;
    border: 1px solid #414965;
    border-radius: 16px;
    padding: 20px;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #C4B5FD !important;
    font-weight: 700 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] p {
    color: #D4D9E7 !important;
    font-size: 15px !important;
}

/* Progress bar */
[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(
        90deg,
        #8B5CF6,
        #6EE7B7
    ) !important;
}

/* Dividers */
hr {
    border-color: #30364D !important;
}

</style>
""", unsafe_allow_html=True)

# Application heading
st.title("🎓 StudyBuddy")

st.caption(
    "Understand concepts. Revise smarter. "
    "Test your knowledge."
)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = initialize_history()

if "display_messages" not in st.session_state:
    st.session_state.display_messages = []


# Store generated study materials

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

# Quiz session state

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = None

if "quiz_attempt" not in st.session_state:
    st.session_state.quiz_attempt = 0

# Sidebar

with st.sidebar:

    st.title("🎓 StudyBuddy")

    st.caption("Your Personal ML Study Assistant")

    st.divider()

    st.subheader("📚 Study Tools")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Linear Regression"
    ).strip()

    level = st.selectbox(
        "Choose learning level",
        ["School", "College", "Professional"],
        index=1
    )

    # Explanation generation

    if st.button(
        "📖 Explain",
        type="primary",
        width="stretch"
    ):

        if topic:

            with st.spinner("Generating explanation..."):

                try:
                    result = study_chain.invoke({
                        "topic": topic,
                        "level": level.lower()
                    })

                    st.session_state.explanation = {
                        "topic": topic,
                        "level": level,
                        "content": result
                    }

                    st.session_state.flashcards = None
                    st.session_state.quiz = None    
                    st.session_state.quiz_answers = None                 

                except Exception as error:
                    st.error(
                        f"Generation failed: {type(error).__name__}"
                    )

        else:
            st.warning("Please enter a topic.")

    # Flashcard generation

    if st.button(
        "🗂️ Flashcards",
        width="stretch"
    ):

        if topic:

            with st.spinner("Generating flashcards..."):

                try:
                    result = make_flashcards(topic)

                    st.session_state.flashcards = result
                    st.session_state.explanation = None
                    st.session_state.quiz = None          
                    st.session_state.quiz_answers = None

                except Exception as error:
                    st.error(
                        f"Generation failed: {type(error).__name__}"
                    )

        else:
            st.warning("Please enter a topic.")

        # Quiz generation

    if st.button(
        "📝 Take a Quiz",
        width="stretch"
    ):

        if topic:

            with st.spinner("Preparing your quiz..."):

                try:
                    result = make_quiz(topic)

                    st.session_state.quiz = result
                    st.session_state.quiz_answers = None
                    st.session_state.quiz_attempt += 1

                    st.session_state.explanation = None
                    st.session_state.flashcards = None

                except Exception as error:
                    st.error(
                        f"Quiz generation failed: "
                        f"{type(error).__name__}"
                    )

        else:
            st.warning("Please enter a topic.")

    st.divider()

    st.subheader("💬 Conversation")

    if st.button("Clear Chat", width="stretch"):

        st.session_state.chat_history = initialize_history()
        st.session_state.display_messages = []

    if st.button("Clear Study Materials", width="stretch"):

        st.session_state.explanation = None
        st.session_state.flashcards = None
        st.session_state.quiz = None
        st.session_state.quiz_answers = None


# Display generated explanation

if st.session_state.explanation is not None:

    explanation = st.session_state.explanation

    st.subheader("📖 Concept Revision")

    with st.container(border=True):

        st.markdown(f"### {explanation['topic']}")

        st.caption(
            f"Learning Level: {explanation['level']}"
        )

        st.markdown(explanation["content"])

    st.divider()


# Display generated flashcards

if st.session_state.flashcards is not None:

    flashcards = st.session_state.flashcards

    st.subheader("🗂️ Practice Flashcards")

    st.caption(
        f"Topic: {flashcards.topic} | "
        f"Total Cards: {len(flashcards.cards)}"
    )

    for i, card in enumerate(flashcards.cards, start=1):

        with st.expander(f"{i}. {card.question}"):

            st.markdown("**Answer**")

            st.write(card.answer)

    st.divider()


# Interactive Quiz Interface

if st.session_state.quiz is not None:

    quiz = st.session_state.quiz

    st.subheader("📝 Knowledge Check")

    st.caption(
        f"Topic: {quiz.topic} | "
        f"Total Questions: {len(quiz.questions)}"
    )

    # Display questions

    if st.session_state.quiz_answers is None:

        answers = []

        for i, question in enumerate(quiz.questions):

            with st.container(border=True):

                st.markdown(
                    f"**Q{i + 1}. {question.question}**"
                )

                selected = st.radio(
                    "Choose your answer",
                    options=range(len(question.options)),
                    format_func=lambda x, q=question: q.options[x],
                    index=None,
                    key=f"quiz_{st.session_state.quiz_attempt}_{i}"
                )

                answers.append(selected)

        # Track completion

        answered = sum(
            answer is not None for answer in answers
        )

        st.progress(answered / len(quiz.questions))

        st.caption(
            f"{answered} of {len(quiz.questions)} "
            "questions answered"
        )

        # Submit answers

        if st.button(
            "Submit Quiz",
            type="primary",
            width="stretch"
        ):

            if None in answers:

                st.warning(
                    "Please answer all questions before submitting."
                )

            else:

                st.session_state.quiz_answers = answers
                st.rerun()

    # Display results

    else:

        answers = st.session_state.quiz_answers

        score = sum(
            answer == question.correct_index
            for answer, question in zip(
                answers,
                quiz.questions
            )
        )

        total = len(quiz.questions)

        percentage = (score / total) * 100

        st.subheader("📊 Quiz Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Score", f"{score}/{total}")

        col2.metric("Accuracy", f"{percentage:.2f}%")

        col3.metric("Incorrect", total - score)

        st.progress(score / total)

        if score == total:
            st.success("Excellent work! All answers are correct.")

        elif score >= total / 2:
            st.info("Good progress! Review the incorrect answers.")

        else:
            st.warning("Keep practising and revisit the concepts.")

        # Review answers

        st.subheader("Answer Review")

        for i, question in enumerate(quiz.questions):

            with st.container(border=True):

                st.markdown(
                    f"**Q{i + 1}. {question.question}**"
                )

                selected = answers[i]

                if selected == question.correct_index:

                    st.success(
                        f"Correct: {question.options[selected]}"
                    )

                else:

                    st.error(
                        f"Your answer: {question.options[selected]}"
                    )

                    st.success(
                        f"Correct answer: "
                        f"{question.options[question.correct_index]}"
                    )

        # Retry the same quiz

        if st.button("🔄 Retry Quiz", width="stretch"):

            st.session_state.quiz_answers = None
            st.session_state.quiz_attempt += 1

            st.rerun()

    st.divider()


# Chat interface
st.subheader("💬 AI Tutor")

if not st.session_state.display_messages:
    st.info("Ask a question about Machine Learning to get started.")


# Display previous conversations
for message in st.session_state.display_messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept user input
if prompt := st.chat_input("Ask me anything about Machine Learning..."):

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("StudyBuddy is thinking..."):

            try:

                reply, updated_history = chat(
                    st.session_state.chat_history,
                    prompt
                )

                # Update LLM conversation history
                st.session_state.chat_history = updated_history

                # Save displayed conversation
                st.session_state.display_messages.extend([
                    {
                        "role": "user",
                        "content": prompt
                    },
                    {
                        "role": "assistant",
                        "content": reply
                    }
                ])

                st.markdown(reply)

            except Exception as error:

                st.error(
                    f"Unable to generate a response. "
                    f"Error type: {type(error).__name__}"
                )