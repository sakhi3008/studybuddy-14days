# Day 07 — Building StudyBuddy with Streamlit

**Challenge:** 14 Days of AI Agents — Indian Data Club × Codebasics  
**Project:** StudyBuddy — Machine Learning Study Assistant  
**Milestone:** StudyBuddy v0.1  
**Status:** ✅ Completed

---

## 1. Learning Objective

The objective of Day 07 was to convert StudyBuddy from a terminal-based AI assistant into an interactive web application using Streamlit.

I integrated the functionalities developed during the previous days into a single application where users can:

- Ask Machine Learning questions.
- Have conversations with contextual memory.
- Generate topic-based explanations.
- Revise concepts using flashcards.
- Take interactive quizzes.
- Evaluate their understanding through scores.

---

## 2. Concepts Learned

| Concept | Description |
|---|---|
| Streamlit | Python framework for building interactive web applications |
| Session State | Stores information across application reruns |
| Widgets | Interactive components such as buttons, dropdowns and text inputs |
| Sidebar | Dedicated section for application controls |
| Chat Interface | Displays conversations between users and AI |
| Expanders | Collapsible sections used to reveal information |
| Progress Bar | Visually represents task completion |
| Metrics | Displays numerical results such as scores and accuracy |
| Application Theming | Customizes colours, backgrounds and visual appearance |

---

## 3. Connecting Previous Learnings

Day 07 brought together the components developed throughout the challenge.

| Day | Previous Learning | Integration in StudyBuddy |
|---|---|---|
| Day 02 | LLM Setup and API Integration | Generates AI responses |
| Day 03 | Open and Closed Models | Understanding model selection |
| Day 04 | Prompt Templates and Chains | Generates concept explanations |
| Day 05 | Structured Outputs and Pydantic | Generates flashcards and quizzes |
| Day 06 | Conversational Memory | Enables contextual conversations |
| Day 07 | Streamlit | Combines these functionalities into a web application |

---

## 4. Files Created and Used

| File | Purpose |
|---|---|
| `app.py` | Main Streamlit application and user interface |
| `requirements.txt` | Project dependencies |
| `.streamlit/config.toml` | Application theme configuration |
| `studybuddy/llm.py` | LLM initialization and configuration |
| `studybuddy/chains.py` | Explanation, flashcard and quiz generation |
| `studybuddy/chat.py` | Conversational memory and chatbot logic |
| `.env` | Stores API credentials locally |
| `Daily/day07/day07.md` | Learning documentation |
| `Daily/day07/day07-results.md` | Application screenshots and experimental results |

---

# 5. Practical Implementation

The following code snippets demonstrate the important implementation logic used in the application. They are shortened for revision purposes.

## Task 01 — Install and Set Up Streamlit

### What I Did

- Activated the existing virtual environment.
- Installed Streamlit.
- Updated `requirements.txt`.
- Created `app.py` in the project root.
- Launched the application locally.

### Commands Used

```powershell
.\.venv\Scripts\Activate.ps1
```

```powershell
python -m pip install streamlit
```

### Initial Application

**File:** `app.py`

```python
import streamlit as st

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StudyBuddy")

st.caption(
    "Your AI-powered Machine Learning Study Assistant"
)

st.success("Streamlit is running successfully!")
```

### Run the Application

```powershell
python -m streamlit run app.py
```

### Local Application URL

```text
http://localhost:8501
```

### What I Learned

- Streamlit converts Python scripts into interactive web applications.
- `st.set_page_config()` configures the application layout.
- `st.title()` displays the application heading.
- `st.caption()` displays supporting text.
- `st.success()` displays a success notification.
- Streamlit runs a local web server to display the application.

---

## Task 02 — Integrate AI Tutor with Conversational Memory

### What I Did

Connected the conversational chatbot developed on Day 06 with the Streamlit application.

### Import Existing Functions

**File:** `app.py`

```python
from studybuddy.chat import chat, initialize_history
```

### Initialize Conversation History

```python
if "chat_history" not in st.session_state:
    st.session_state.chat_history = initialize_history()

if "display_messages" not in st.session_state:
    st.session_state.display_messages = []
```

Two separate histories were maintained.

| Variable | Purpose |
|---|---|
| `chat_history` | Stores conversation context supplied to the LLM |
| `display_messages` | Stores messages displayed in the application |

### Display Previous Messages

```python
for message in st.session_state.display_messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])
```

### Receive User Input

```python
prompt = st.chat_input(
    "Ask me anything about Machine Learning..."
)
```

### Generate AI Response

```python
if prompt:

    reply, updated_history = chat(
        st.session_state.chat_history,
        prompt
    )

    st.session_state.chat_history = updated_history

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

    st.rerun()
```

### Workflow

```mermaid
flowchart TD
    A[User enters a question] --> B[Retrieve conversation history]
    B --> C[Add current user message]
    C --> D[Prepare context for LLM]
    D --> E[Generate AI response]
    E --> F[Update conversation history]
    F --> G[Store messages in Session State]
    G --> H[Display conversation]
```

### Experiment — Testing Conversational Memory

| User Input | AI Response |
|---|---|
| My name is Sakhi. | Hello Sakhi! |
| What is supervised learning? | Explained supervised learning using labelled data |
| What is my name? | Your name is Sakhi. |

### Observation

The chatbot successfully recalled my name during the recorded conversation.

However, recall varied across repeated experiments.

The application uses limited conversation memory, where the system message and recent conversation messages are supplied to the model.

As conversations become longer, older information may fall outside the retained context.

### What I Learned

- LLMs require previous conversation context to answer follow-up questions.
- Visible chat history and model memory can be different.
- Limited memory helps control token consumption.
- Clearing the chat resets the conversation.
- AI-generated responses can vary across repeated requests.

---

## Task 03 — Understand Streamlit Session State

### What is Session State?

Streamlit normally reruns the Python script whenever a user interacts with a widget.

For example:

- Clicking a button.
- Selecting a dropdown option.
- Answering a quiz question.
- Submitting a chat message.

Without session state, ordinary Python variables may be initialized again during each rerun, causing previously generated information to disappear.

`st.session_state` preserves information across reruns within the same session.

### Initialize Study Materials

**File:** `app.py`

```python
if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = None

if "quiz_attempt" not in st.session_state:
    st.session_state.quiz_attempt = 0
```

### Session State Variables

| Variable | Purpose |
|---|---|
| `chat_history` | Maintains LLM conversation context |
| `display_messages` | Maintains visible conversation history |
| `explanation` | Stores generated revision points |
| `flashcards` | Stores generated flashcards |
| `quiz` | Stores generated quiz questions |
| `quiz_answers` | Stores submitted quiz answers |
| `quiz_attempt` | Tracks different quiz attempts |

### Example

A user generates three quiz questions and selects an answer.

Streamlit reruns the application after the selection.

Session state ensures that the same quiz remains available without generating another set of questions.

### What I Learned

- Session state preserves application data across reruns.
- It helps prevent unnecessary LLM API calls.
- Different features can maintain independent states.
- Session state is temporary and does not provide permanent database storage.

---

## Task 04 — Create the Sidebar and Study Controls

### What I Did

Created a sidebar where users can enter a Machine Learning topic, select their learning level and choose a study activity.

**File:** `app.py`

```python
with st.sidebar:

    st.title("🎓 StudyBuddy")

    st.caption(
        "Your Personal ML Study Assistant"
    )

    st.subheader("📚 Study Tools")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Linear Regression"
    )

    level = st.selectbox(
        "Choose learning level",
        ["School", "College", "Professional"],
        index=1
    )

    explain_button = st.button(
        "📖 Explain",
        type="primary"
    )

    flashcard_button = st.button(
        "🗂️ Flashcards"
    )

    quiz_button = st.button(
        "📝 Take a Quiz"
    )
```

### Available Learning Levels

| Level | Expected Explanation |
|---|---|
| School | Simple language and everyday examples |
| College | Conceptual understanding and technical details |
| Professional | Advanced concepts and practical applications |

The selected learning level is passed to the explanation chain.

### What I Learned

- `st.sidebar` organizes application controls.
- `st.text_input()` collects user input.
- `st.selectbox()` provides predefined choices.
- `st.button()` triggers specific actions.
- A well-organized interface makes application navigation easier.

---

## Task 05 — Integrate Concept Explanations

### What I Did

Reused the `study_chain` developed on Day 04 to generate topic-based revision points.

### Import Study Chain

**File:** `app.py`

```python
from studybuddy.chains import study_chain
```

### Generate Explanation

```python
if explain_button:

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:

        with st.spinner("Generating explanation..."):

            st.session_state.explanation = (
                study_chain.invoke({
                    "topic": topic,
                    "level": level.lower()
                })
            )

            st.session_state.flashcards = None
            st.session_state.quiz = None
            st.session_state.quiz_answers = None
```

### Display Explanation

```python
if st.session_state.explanation:

    st.subheader("📖 Concept Revision")

    st.markdown(
        st.session_state.explanation
    )
```

### Workflow

```mermaid
flowchart TD
    A[Enter ML Topic] --> B[Select Learning Level]
    B --> C[Click Explain]
    C --> D[Explanation Prompt]
    D --> E[LLM]
    E --> F[Output Parser]
    F --> G[Generated Explanation]
    G --> H[Revision Prompt]
    H --> I[LLM]
    I --> J[Output Parser]
    J --> K[Three Revision Points]
    K --> L[Display in Streamlit]
```

### Experiment

| Parameter | Value |
|---|---|
| Topic | Introduction to Machine Learning |
| Learning Level | College |
| Function | `study_chain.invoke()` |
| Output | Three revision points |

### Generated Output Summary

- Learning patterns from labelled data.
- Collecting data, extracting features and training a classifier.
- Spam detection using a Naive Bayes classifier.

### Observation

The application successfully generated concise revision points.

However, the explanation focused primarily on supervised learning. Machine Learning also includes unsupervised learning and reinforcement learning.

This highlighted the importance of checking the factual completeness of AI-generated content.

### What I Learned

- Existing LangChain workflows can be reused in web applications.
- User inputs can dynamically control prompt templates.
- The output of one chain can become the input of another chain.
- AI-generated content requires factual evaluation even when the output format is correct.

---

## Task 06 — Integrate Interactive Flashcards

### What I Did

Connected the structured flashcard generator developed on Day 05 to the Streamlit interface.

### Import Flashcard Generator

**File:** `app.py`

```python
from studybuddy.chains import make_flashcards
```

### Generate Flashcards

```python
if flashcard_button:

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:

        with st.spinner("Generating flashcards..."):

            st.session_state.flashcards = (
                make_flashcards(topic)
            )

            st.session_state.explanation = None
            st.session_state.quiz = None
            st.session_state.quiz_answers = None
```

### Display Interactive Flashcards

```python
if st.session_state.flashcards:

    flashcards = st.session_state.flashcards

    st.subheader("🗂️ Practice Flashcards")

    for index, card in enumerate(
        flashcards.cards,
        start=1
    ):

        with st.expander(
            f"{index}. {card.question}"
        ):

            st.markdown("**Answer**")
            st.write(card.answer)
```

### Workflow

```mermaid
flowchart TD
    A[Enter Topic] --> B[Click Flashcards]
    B --> C[make_flashcards]
    C --> D[Flashcard Prompt]
    D --> E[LLM]
    E --> F[Pydantic Schema Validation]
    F --> G[Structured FlashcardSet]
    G --> H[Store in Session State]
    H --> I[Display Expandable Questions]
    I --> J[Click to Reveal Answer]
```

### Experiment

**Topic:** Supervised Learning

**Total Flashcards Generated:** 5

| No. | Generated Question |
|---|---|
| 1 | What is supervised learning? |
| 2 | What are common supervised learning algorithms? |
| 3 | What is the role of the loss function in supervised learning? |
| 4 | How is model performance evaluated in supervised learning? |
| 5 | What is overfitting in supervised learning? |

### Sample Flashcard

**Question:** What is supervised learning?

**Answer:** Learning a mapping from inputs to outputs using labelled data.

### Observation

The application successfully generated five flashcards with expandable answers.

Users can attempt to recall an answer before revealing it.

### What I Learned

- Structured outputs simplify rendering AI-generated information.
- Pydantic objects provide direct access to individual fields.
- `st.expander()` creates collapsible sections.
- Flashcards support active recall and self-paced revision.

---

## Task 07 — Integrate Interactive Quiz and Evaluation

> Additional feature implemented beyond the core Day 07 requirements.

### What I Did

Extended the application by integrating the quiz generator developed on Day 05.

The quiz functionality includes:

- Dynamic question generation.
- Multiple-choice answers.
- Answer selection.
- Completion tracking.
- Input validation.
- Automatic scoring.
- Accuracy calculation.
- Answer review.
- Quiz retry.

### Import Quiz Generator

**File:** `app.py`

```python
from studybuddy.chains import make_quiz
```

### Generate Quiz

```python
if quiz_button:

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:

        with st.spinner("Generating quiz..."):

            st.session_state.quiz = make_quiz(topic)

            st.session_state.quiz_answers = None
            st.session_state.quiz_attempt += 1

            st.session_state.explanation = None
            st.session_state.flashcards = None
```

### Display Questions and Options

```python
quiz = st.session_state.quiz

selected_answers = []

for index, question in enumerate(quiz.questions):

    st.write(
        f"Q{index + 1}. {question.question}"
    )

    answer = st.radio(
        "Choose your answer",
        options=range(len(question.options)),
        format_func=lambda i, q=question: q.options[i],
        index=None,
        key=f"quiz_{st.session_state.quiz_attempt}_{index}"
    )

    selected_answers.append(answer)
```

### Why Use `index=None`?

It ensures that no answer is automatically selected when the quiz appears.

The learner must actively choose an option.

### Track Quiz Progress

```python
total_questions = len(quiz.questions)

answered = sum(
    answer is not None
    for answer in selected_answers
)

st.progress(answered / total_questions)

st.caption(
    f"{answered} of {total_questions} questions answered"
)
```

### Validate Quiz Submission

```python
if st.button("Submit Quiz", type="primary"):

    if None in selected_answers:

        st.warning(
            "Please answer all questions before submitting."
        )

    else:

        st.session_state.quiz_answers = selected_answers

        st.rerun()
```

### Calculate Quiz Score

```python
answers = st.session_state.quiz_answers

score = sum(
    answer == question.correct_index
    for answer, question in zip(
        answers,
        quiz.questions
    )
)

total = len(quiz.questions)

accuracy = (score / total) * 100

incorrect = total - score
```

### Display Quiz Results

```python
st.subheader("📊 Quiz Results")

col1, col2, col3 = st.columns(3)

col1.metric("Score", f"{score}/{total}")

col2.metric("Accuracy", f"{accuracy:.2f}%")

col3.metric("Incorrect", incorrect)
```

### Retry Quiz

```python
if st.button("Retry Quiz"):

    st.session_state.quiz_answers = None

    st.session_state.quiz_attempt += 1

    st.rerun()
```

### Quiz Evaluation Workflow

```mermaid
flowchart TD
    A[Enter Topic] --> B[Generate Quiz]
    B --> C[Structured Quiz Output]
    C --> D[Display MCQs]
    D --> E[Select Answers]
    E --> F[Update Progress Bar]
    F --> G[Submit Quiz]
    G --> H{All Questions Answered?}

    H -->|No| I[Display Warning]
    I --> E

    H -->|Yes| J[Compare Answers with Answer Key]
    J --> K[Calculate Score and Accuracy]
    K --> L[Display Quiz Results]
    L --> M[Review Answers]
    M --> N{Retry Quiz?}

    N -->|Yes| D
    N -->|No| O[Finish]
```

### Experiment 01 — Incomplete Quiz Submission

| Parameter | Result |
|---|---|
| Topic | Overfitting |
| Total Questions | 3 |
| Questions Answered | 2 |
| Questions Unanswered | 1 |
| Submission | Prevented |
| Validation | Successful |

**Warning Message**

```text
Please answer all questions before submitting.
```

### Experiment 02 — Completed Quiz Submission

**Topic:** Overfitting

| Question | Correct Answer |
|---|---|
| What is overfitting? | Model performs well on training data but poorly on new data |
| Which technique helps reduce overfitting? | Increase the amount of training data |
| What is a sign of overfitting? | High training accuracy but low validation accuracy |

### Final Quiz Results

| Metric | Result |
|---|---|
| Total Questions | 3 |
| Correct Answers | 3 |
| Incorrect Answers | 0 |
| Score | 3/3 |
| Accuracy | 100% |

### Accuracy Formula

$$
Accuracy = \frac{Correct\ Answers}{Total\ Questions} \times 100
$$

$$
Accuracy = \frac{3}{3} \times 100 = 100\%
$$

### What I Learned

- `st.radio()` allows users to select one answer.
- Unique widget keys prevent conflicts between questions.
- `st.progress()` visually represents completion.
- `st.metric()` displays numerical results.
- `st.columns()` organizes components horizontally.
- Python can evaluate answers using the generated answer key.
- Session state prevents quiz regeneration during answer selection.
- The correctness of the generated answer key still requires verification.

---

## Task 08 — Implement Clear Chat and Clear Study Materials

### What I Did

Added separate controls to reset conversations and generated study materials independently.

### Clear Chat

```python
if st.button("Clear Chat"):

    st.session_state.chat_history = initialize_history()

    st.session_state.display_messages = []

    st.rerun()
```

### Clear Study Materials

```python
if st.button("Clear Study Materials"):

    st.session_state.explanation = None

    st.session_state.flashcards = None

    st.session_state.quiz = None

    st.session_state.quiz_answers = None

    st.session_state.quiz_attempt += 1

    st.rerun()
```

### Difference Between Both Actions

| Clear Chat | Clear Study Materials |
|---|---|
| Removes conversation history | Removes generated explanations |
| Resets conversational memory | Removes flashcards |
| Starts a fresh conversation | Removes quiz questions and results |
| Preserves study materials | Preserves conversation history |

### What I Learned

- Different application features should maintain independent states.
- Resetting one feature should preserve unrelated information.
- `st.rerun()` refreshes the interface after updating session state.

---

## Task 09 — Improve Application UI and UX

### What I Observed

During initial testing, I noticed that some application components required visual improvements.

- White text on bright turquoise buttons was difficult to read.
- Button contrast needed improvement.
- Some sections required better spacing.
- Study tools and conversation controls needed clearer organization.

### What I Changed

- Introduced a dark theme with purple accents.
- Improved button readability.
- Refined spacing between components.
- Organized sidebar controls into separate sections.
- Improved visual consistency.
- Added a clear application tagline.

### Theme Configuration

**File:** `.streamlit/config.toml`

```toml
[theme]
base = "dark"
primaryColor = "#7545C5"
backgroundColor = "#0E1019"
secondaryBackgroundColor = "#171B2C"
textColor = "#F1F5F9"
font = "sans serif"
```

### Colour Palette

| Component | Colour | Hex Code |
|---|---|---|
| Primary Buttons | Purple | `#7545C5` |
| Main Background | Dark Navy | `#0E1019` |
| Secondary Background | Midnight Blue | `#171B2C` |
| Main Text | Off White | `#F1F5F9` |

### Final Application Tagline

> Understand concepts. Revise smarter. Test your knowledge.

### What I Learned

- UI refers to the visual appearance of an application.
- UX refers to how easily users can interact with the application.
- Colour contrast directly affects readability.
- Consistent spacing improves visual organization.
- Functional testing and usability testing are both important.

---

# 6. Complete Application Workflow

```mermaid
flowchart TD
    A[User Opens StudyBuddy] --> B[Initialize Session State]
    B --> C[Streamlit Interface]

    C --> D[AI Tutor]
    C --> E[Explain]
    C --> F[Flashcards]
    C --> G[Quiz]

    D --> H[Conversation History]
    H --> I[Chat Function]

    E --> J[Topic and Learning Level]
    J --> K[Study Chain]

    F --> L[Flashcard Generator]
    G --> M[Quiz Generator]

    I --> N[LLM]
    K --> N
    L --> N
    M --> N

    N --> O[Process Generated Output]
    O --> P[Update Session State]

    P --> Q[Chat Response]
    P --> R[Revision Points]
    P --> S[Expandable Flashcards]
    P --> T[Interactive MCQs]

    T --> U[Python-based Evaluation]
    U --> V[Score and Accuracy]
```

---

# 7. Streamlit Components Used

| Component | Purpose |
|---|---|
| `st.set_page_config()` | Configures application settings |
| `st.title()` | Displays the main heading |
| `st.subheader()` | Displays section headings |
| `st.caption()` | Displays supporting information |
| `st.sidebar` | Creates sidebar controls |
| `st.text_input()` | Accepts a topic |
| `st.selectbox()` | Selects a learning level |
| `st.button()` | Triggers an action |
| `st.chat_input()` | Accepts conversational input |
| `st.chat_message()` | Displays chat messages |
| `st.session_state` | Preserves application information |
| `st.markdown()` | Displays formatted content |
| `st.expander()` | Creates interactive flashcards |
| `st.radio()` | Displays multiple-choice options |
| `st.progress()` | Tracks quiz completion |
| `st.metric()` | Displays quiz results |
| `st.columns()` | Organizes horizontal components |
| `st.spinner()` | Displays a loading indicator |
| `st.warning()` | Displays validation warnings |
| `st.error()` | Displays error messages |
| `st.rerun()` | Reruns the application |

---

# 8. Challenges Faced and Solutions

| Challenge | Reason | Solution / Learning |
|---|---|---|
| Chatbot occasionally forgot my name | Limited conversation context or variable model behaviour | Understood the limitations of short-term memory |
| Previous messages disappeared after clearing chat | Conversation state was reset | Confirmed expected behaviour |
| Different responses for the same question | Generative model variability | Evaluate meaning and factual accuracy |
| Application reruns after interactions | Streamlit execution model | Used session state |
| Risk of quiz regeneration | Widget interactions trigger reruns | Stored generated questions in session state |
| Incomplete quiz submission | Some questions remained unanswered | Added input validation |
| Poor button readability | Insufficient colour contrast | Updated the application theme |
| Incomplete conceptual explanation | AI-generated content may omit important information | Identified the need for factual evaluation |

---

# 9. Application Features Implemented

| Feature | Status |
|---|---|
| Streamlit Web Application | ✅ Implemented |
| AI Tutor | ✅ Implemented |
| Conversational Memory | ✅ Implemented |
| Topic Input | ✅ Implemented |
| Learning-Level Selection | ✅ Implemented |
| Concept Explanations | ✅ Implemented |
| Interactive Flashcards | ✅ Implemented |
| Interactive Quiz | ✅ Implemented |
| Quiz Progress Tracking | ✅ Implemented |
| Answer Validation | ✅ Implemented |
| Automatic Scoring | ✅ Implemented |
| Accuracy Calculation | ✅ Implemented |
| Quiz Retry | ✅ Implemented |
| Clear Chat | ✅ Implemented |
| Clear Study Materials | ✅ Implemented |
| Custom Dark Theme | ✅ Implemented |

---

# 10. Experimental Results

The application screenshots, feature demonstrations and UI improvements are documented separately.

📸 ** [View Practical Experiments, Screenshots and Results](day07-results.md)**

The results include:

- Initial Streamlit interface.
- AI Tutor and conversational memory.
- Concept revision.
- Interactive flashcards.
- Quiz submission validation.
- Quiz evaluation and results.
- Updated application interface.

---

# 11. Key Takeaways

- Streamlit enables rapid development of Python-based AI applications.
- Existing LangChain workflows can be integrated into a graphical interface.
- Session state is essential for maintaining interactive application data.
- Conversational memory and visible chat history serve different purposes.
- Structured outputs make AI responses easier to process and display.
- Python handles application logic, validation and score calculation.
- AI-generated content requires factual evaluation alongside schema validation.
- UI design, accessibility and user experience are important parts of application development.
- Reusable and modular code simplifies feature integration.

---

# 12. Final Outcome

Successfully developed **StudyBuddy v0.1**, an interactive AI-powered Machine Learning study assistant.

The application now allows users to follow a complete learning cycle.

```mermaid
flowchart LR
    A[Learn] --> B[Revise]
    B --> C[Practice]
    C --> D[Evaluate]
    D --> A
```

- **Learn** — Understand Machine Learning concepts.
- **Revise** — Generate concise revision points.
- **Practice** — Use interactive flashcards and quizzes.
- **Evaluate** — Assess understanding through quiz results.

Day 07 marked the first major milestone of the challenge by bringing the individual AI components developed during the previous six days together into a functional web application.

---

**🎯 Milestone Achieved — StudyBuddy v0.1**

**Progress — 7/14 Days Completed (50%)**

