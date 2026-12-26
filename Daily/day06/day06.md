# Day 06 — A Chatbot That Remembers

**Date:** 26 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy — Machine Learning Study Assistant

---

## 1. Learning Objectives

- Understand why LLMs are stateless.
- Learn how conversation history provides memory to an LLM.
- Understand different message types in LangChain.
- Understand token consumption and context window limitations.
- Implement conversation history trimming.
- Define a chatbot persona using a system message.
- Build a reusable, interactive Machine Learning chatbot.
- Compare memory retention before and after history trimming.

---

## 2. Key Concepts

### 2.1 Stateless LLMs

LLMs are generally stateless across independent API calls. This means they do not automatically retain information from previous requests.

Each independent API request is processed using the information supplied in that request.

**Example:**

First API call:

- User: My name is Sakhi.
- AI: Nice to meet you, Sakhi!

Second independent API call:

- User: What is my name?
- AI: I don't have that information.

The second request does not contain the information provided in the first request.

This is why applications need to manage conversation history.

**Key learning:** The LLM does not independently remember previous API calls. The application provides the previous context.

---

### 2.2 Conversation History

Conversation history is a collection of previous user messages and AI responses.

Instead of sending only the latest question, the application sends the previous messages along with the new question.

**Example:**

```text
System: You are a helpful study assistant.
Human: My name is Sakhi.
AI: Nice to meet you, Sakhi!
Human: What is my name?
```

Because the previous messages are included, the LLM can identify the user's name and provide a context-aware response.

### Stateless vs Context-Aware Chatbot

| Parameter | Stateless LLM Call | Chatbot with History |
|---|---|---|
| Previous messages | Not supplied | Supplied |
| Conversation continuity | Limited | Supported |
| Context awareness | Current request only | Current and retained previous messages |
| Memory management | Not implemented | Managed by the application |
| Follow-up questions | May lack context | Can use earlier context |

---

### 2.3 LangChain Message Types

LangChain represents conversations using different message objects.

| Message Type | Purpose | Example |
|---|---|---|
| `SystemMessage` | Defines instructions, behaviour and persona | You are a friendly ML teacher. |
| `HumanMessage` | Represents the user's input | What is supervised learning? |
| `AIMessage` | Represents the model's response | Supervised learning uses labeled data. |

```python
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
```

### Conversation Structure

```mermaid
flowchart TD
    A[Conversation History] --> B[SystemMessage]
    A --> C[HumanMessage]
    A --> D[AIMessage]
    B --> E[Instructions and Persona]
    C --> F[User Input]
    D --> G[Generated Response]
```

The model processes the sequence of messages in their respective roles.

---

### 2.4 Chatbot Persona

A persona defines how a chatbot should communicate, behave and respond to users.

It is commonly specified through the system message.

For StudyBuddy, the persona includes:

- Friendly and encouraging communication.
- Clear Machine Learning explanations.
- Relevant examples.
- Supportive feedback when learners make mistakes.
- Check-your-understanding questions.
- Avoiding invented personal information.

The persona remains part of the conversation context throughout the session.

System instructions guide model behaviour, but they do not guarantee perfect compliance.

---

### 2.5 Tokens and Conversation History

Tokens are units of text processed by an LLM.

When conversation history is sent repeatedly, older messages contribute to the input token count.

As the conversation grows:

- More input tokens may be processed.
- API costs may increase, depending on provider pricing.
- Response latency may increase.
- The available context window may become insufficient.

**Example:**

```text
Turn 1: System + Human + AI
Turn 2: System + Previous Messages + New Human + New AI
Turn 3: System + All Previous Messages + New Human + New AI
```

Each completed conversation turn adds two messages:

1. HumanMessage
2. AIMessage

For full conversation history:

```text
Total stored messages = 1 + (2 × completed turns)
```

The first message is the system message.

---

### 2.6 Context Window

The context window represents the amount of information an LLM can process within its supported token budget.

The context includes information such as:

- System instructions.
- Previous conversation messages.
- Current user input.
- Additional documents or retrieved information.
- The generated response, depending on the model's token budgeting.

A context window is measured in tokens, not simply the number of messages.

For example, one lengthy Machine Learning explanation may contain more tokens than several short messages.

---

### 2.7 Full Conversation History

Full conversation history retains all messages generated during the current session.

**Advantages:**

- Preserves earlier conversation details.
- Supports context-aware follow-up questions.
- Maintains continuity throughout the session.

**Limitations:**

- History grows continuously.
- Token consumption can increase.
- Long conversations may exceed the context window.
- Data is lost when the application terminates unless separately persisted.

---

### 2.8 History Trimming

History trimming removes older messages while retaining recent conversation context.

The Day 06 challenge requires keeping:

- The original system message.
- The last four conversation messages.

Four conversation messages usually represent two complete user–assistant exchanges.

```text
Before trimming:

System Message
Human Message 1
AI Message 1
Human Message 2
AI Message 2
Human Message 3
AI Message 3

After trimming:

System Message
Human Message 2
AI Message 2
Human Message 3
AI Message 3
```

### Full History vs Trimmed History

| Parameter | Full History | Trimmed History |
|---|---|---|
| History size | Grows continuously | Limited message count |
| Earlier information | Retained | May be removed |
| Recent information | Retained | Retained |
| Token consumption | Can increase continuously | More controlled, depending on message lengths |
| Memory retention | Stronger access to conversation context | Limited to retained context |
| Main limitation | Context growth | Loss of older information |

---

## 3. Project Implementation

Today, StudyBuddy was extended with conversational memory and a defined teaching persona.

### Files Created

```text
studybuddy-14days/
├── Daily/
│   └── day06/
│       ├── day06.md
│       ├── day06-results.md
│       ├── full-history-transcript.txt
│       ├── trimmed-history-transcript.txt
│       └── result_images/
└── studybuddy/
    ├── llm.py
    ├── chains.py
    ├── schemas.py
    └── chat.py
```

| File | Purpose |
|---|---|
| `llm.py` | Existing reusable LLM configuration |
| `chat.py` | Conversation history, persona, chat loop and trimming |
| `day06.md` | Learning notes and implementation details |
| `day06-results.md` | Experimental screenshots and observations |
| Transcript files | Complete terminal conversations |

No additional Python packages or API keys were required.

The existing explanation, flashcard and quiz functionalities were retained.

---

## 4. Task 01 — Define StudyBuddy's Persona

**File:** `studybuddy/chat.py`

```python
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
```

### How It Works

- `get_llm()` initializes the existing configured LLM.
- `SYSTEM_PROMPT` defines StudyBuddy's personality and teaching behaviour.
- The system prompt instructs the model to explain, encourage and evaluate learner understanding.

---

## 5. Task 02 — Initialize Conversation History

```python
def initialize_history():

    return [SystemMessage(content=SYSTEM_PROMPT)]
```

The function creates a new conversation containing one initial system message.

Initially:

```text
history = [SystemMessage]
```

After one completed conversation turn:

```text
history = [
    SystemMessage,
    HumanMessage,
    AIMessage
]
```

This list acts as StudyBuddy's short-term conversational memory.

---

## 6. Task 03 — Build the Full-History Chatbot

### Original Chat Function

```python
def chat(history, user_text):

    updated_history = history + [
        HumanMessage(content=user_text)
    ]

    reply = llm.invoke(updated_history)

    updated_history.append(reply)

    return reply.content, updated_history
```

### Code Breakdown

| Code | Purpose |
|---|---|
| `history` | Contains previous conversation messages |
| `user_text` | Contains the current user input |
| `HumanMessage(content=user_text)` | Converts user input into a message object |
| `history + [...]` | Creates an updated conversation history |
| `llm.invoke(updated_history)` | Sends the conversation context to the model |
| `updated_history.append(reply)` | Stores the AI response |
| `reply.content` | Accesses the generated response content |
| `return reply.content, updated_history` | Returns the response and updated history |

### Full Conversation History Workflow

```mermaid
flowchart TD
    A[Initialize System Message] --> B[Receive User Input]
    B --> C[Add HumanMessage to History]
    C --> D[Send Full History to LLM]
    D --> E[Generate Context-Aware Reply]
    E --> F[Append AIMessage to History]
    F --> G[Display Response]
    G --> H{Continue Chat?}
    H -->|Yes| B
    H -->|No| I[End Conversation]
```

---

## 7. Task 04 — Build an Interactive Terminal Chat Loop

The chatbot continuously accepts user input until the user enters `exit` or `quit`.

```python
if __name__ == "__main__":

    history = initialize_history()

    print("=" * 60)
    print("STUDYBUDDY - ML CHAT ASSISTANT")
    print("Mode: Full Conversation History")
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
```

### Important Python Concepts

| Component | Purpose |
|---|---|
| `if __name__ == "__main__"` | Executes the terminal chat loop when the file is run directly as a module |
| `while True` | Keeps the conversation running |
| `input()` | Accepts user input |
| `.strip()` | Removes surrounding whitespace |
| `.lower()` | Allows case-insensitive exit commands |
| `break` | Terminates the loop |
| `continue` | Skips empty user inputs |
| `len(history)` | Counts stored message objects |

### Run the Chatbot

```powershell
python -m studybuddy.chat
```

---

## 8. Experiment 01 — Full Conversation History

### Objective

Test whether StudyBuddy can recall earlier personal details after discussing unrelated Machine Learning concepts.

The name and exam date were used as sample memory-test information.

### Conversation Sequence

| Turn | User Input | Stored Messages |
|---|---|---:|
| Initial | System instructions | 1 |
| 1 | My name is Sakhi and my exam is on 15 January 2027. | 3 |
| 2 | What is supervised learning? | 5 |
| 3 | Answered the follow-up MCQ | 7 |
| 4 | What is logistic regression? | 9 |
| 5 | Explain gradient descent briefly. | 11 |
| 6 | What is my name and when is my exam? | 13 |

### Actual Memory Test

**User:**

> What is my name and when is my exam?

**StudyBuddy:**

> You're Sakhi, and your exam is scheduled for 15 January 2027. Good luck!

### Experimental Observations

- StudyBuddy successfully recalled both personal details.
- All earlier messages remained available in the conversation history.
- Message count increased by two after every completed turn.
- StudyBuddy provided explanations, examples and follow-up questions.
- StudyBuddy correctly evaluated the learner's supervised learning MCQ response.
- Some generated explanations were lengthy.
- The logistic regression response ended abruptly during a follow-up question. The output token limit is one possible cause, but this was not confirmed.

### Result

Full conversation history successfully enabled context retention across multiple conversation turns.

[View Full Conversation Transcript](full-history-transcript.txt)

---

## 9. Task 05 — Implement History Trimming

According to the official challenge, the chatbot must retain:

**System Message + Last Four Conversation Messages**

### Trimming Function

Added below `initialize_history()` in `studybuddy/chat.py`:

```python
def trim_history(history, max_messages=4):

    system_message = history[0]

    recent_messages = history[1:][-max_messages:]

    return [system_message] + recent_messages
```

### Code Breakdown

| Code | Purpose |
|---|---|
| `max_messages=4` | Defines the default number of recent conversation messages to retain |
| `history[0]` | Selects the original system message |
| `history[1:]` | Separates conversation messages from the system message |
| `[-max_messages:]` | Retrieves the last four conversation messages |
| `[system_message] + recent_messages` | Combines the system message with the recent conversation |

The function assumes an initialized history and a positive message limit.

### How Python List Slicing Works

```python
history[1:]
```

Returns every message except the first system message.

```python
history[1:][-4:]
```

Returns the last four conversation messages.

Separating the system message first prevents it from being accidentally duplicated when the conversation is short.

### History Trimming Workflow

```mermaid
flowchart TD
    A[Complete Updated History] --> B[Separate System Message]
    B --> C[Extract Conversation Messages]
    C --> D[Select Last 4 Messages]
    D --> E[Combine with System Message]
    E --> F[Maximum 5 Stored Messages]
```

---

## 10. Task 06 — Update the Chat Function

The original `chat()` function was updated to include history trimming.

```python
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
```

### How It Works

1. Receive the current user message.
2. Add it to the retained conversation history.
3. Send the history and latest input to the LLM.
4. Generate an AI response.
5. Append the response to the history.
6. Retain only the system message and last four conversation messages.
7. Return the reply and trimmed history.

### Supported Memory Approaches

```python
chat(history, user_text)
```

Uses trimmed conversation history by default.

```python
chat(history, user_text, max_messages=None)
```

Disables trimming and retains the complete conversation history.

This makes the function reusable for different memory requirements.

**Important:** The five-message limit applies to stored history after a completed turn. When a new user message is appended, the LLM may receive six messages before generating its reply.

---

## 11. Final Implementation — chat.py

```python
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
```

---

## 12. Experiment 02 — Trimmed Conversation History

### Objective

Understand how limiting conversation history affects StudyBuddy's ability to recall earlier information.

### Run the Updated Chatbot

```powershell
python -m studybuddy.chat
```

A fresh conversation session was started.

### Conversation Sequence

| Turn | User Input | Stored Messages |
|---|---|---:|
| Initial | System instructions | 1 |
| 1 | My name is Sakhi and my exam is on 15 January 2027. | 3 |
| 2 | What is supervised learning? | 5 |
| 3 | Answered the follow-up question about supervised and unsupervised learning | 5 |
| 4 | What is logistic regression? | 5 |
| 5 | Explain gradient descent briefly. | 5 |
| 6 | What is my name and when is my exam? | 5 |

### Actual Memory Test

**User:**

> What is my name and when is my exam?

**StudyBuddy:**

> I don't have that information.

### Experimental Observations

- Stored conversation history never exceeded five messages.
- The system message remained available.
- Older conversation messages were removed.
- StudyBuddy continued answering Machine Learning questions.
- Friendly communication and follow-up questions were retained.
- StudyBuddy could not recall the name and exam date during the final memory test.
- Instead of inventing personal details, the model acknowledged that the information was unavailable.

### Result

History trimming successfully controlled the number of stored messages but resulted in the loss of earlier personal information.

[View Trimmed Conversation Transcript](trimmed-history-transcript.txt)

---

## 13. Understanding When Information Was Forgotten

| Conversation Stage | Observation |
|---|---|
| After Turn 1 | Name and exam date were retained. |
| After Turn 2 | Both details remained in conversation history. |
| After Turn 3 | The original message containing both details was removed. |
| After Turn 4 | The learner's name remained temporarily available through a repeated AI response. |
| After Turn 5 | Neither personal detail appeared in the retained conversation messages. |
| Turn 6 | StudyBuddy could not recall either detail. |

The exact point at which recall became impossible was not independently tested at every turn. However, the retained messages show when the original information was removed, and the final test confirmed the memory failure.

### Important Finding

Information may temporarily survive history trimming when it is repeated in later conversation messages.

Removing the original message does not necessarily remove every reference to that information.

---

## 14. Comparative Experimental Analysis

### Message Count Comparison

| Turn | Full History | Trimmed History |
|---|---:|---:|
| Initial | 1 | 1 |
| Turn 1 | 3 | 3 |
| Turn 2 | 5 | 5 |
| Turn 3 | 7 | 5 |
| Turn 4 | 9 | 5 |
| Turn 5 | 11 | 5 |
| Turn 6 | 13 | 5 |

### Functional Comparison

| Parameter | Full History | Trimmed History |
|---|---|---|
| Final stored messages | 13 | 5 |
| Name recall | Successful | Unsuccessful |
| Exam date recall | Successful | Unsuccessful |
| Persona retention | Successful | Successful |
| Context retention | Full retained session | Recent messages only |
| History growth | Continuous | Limited |
| Earlier information | Available | Removed over time |

### Message Count Reduction

```text
Reduction = ((13 - 5) / 13) × 100

          = 61.54%
```

History trimming reduced the final number of stored messages by approximately 61.54%.

This does not represent measured token savings, latency improvement or API cost reduction because those metrics were not recorded.

Both experiments followed similar conversation sequences, although their generated responses and follow-up questions differed.

---

## 15. StudyBuddy Persona Testing

The chatbot persona was evaluated during both experiments.

| Expected Behaviour | Observed Result |
|---|---|
| Friendly communication | Passed |
| Encouraging the learner | Passed |
| Providing practical examples | Observed |
| Asking check-your-understanding questions | Observed |
| Evaluating learner responses | Observed |
| Maintaining teaching behaviour after trimming | Passed |
| Avoiding invented personal details | Passed in the memory test |

### Additional Content Observation

During the supervised learning discussion, the distinction between unlabeled and unstructured data became relevant.

Unsupervised learning uses unlabeled data, but that data is not necessarily unstructured. Both supervised and unsupervised learning can work with structured or unstructured data.

This reinforces the Day 05 learning that AI-generated educational content should be reviewed for factual accuracy and completeness.

---

## 16. Overall StudyBuddy Chat Architecture

```mermaid
flowchart TD
    A[Start StudyBuddy] --> B[Initialize System Message]
    B --> C[Receive User Input]
    C --> D{Exit or Quit?}
    D -->|Yes| E[End Conversation]
    D -->|No| F[Append HumanMessage]
    F --> G[Send Retained History to LLM]
    G --> H[Generate Response]
    H --> I[Append AIMessage]
    I --> J{Trimming Enabled?}
    J -->|Yes| K[Keep System Message and Last 4 Messages]
    J -->|No| L[Retain Full History]
    K --> M[Display Reply and Message Count]
    L --> M
    M --> C
```

The architecture combines LLM generation with conventional Python state management.

---

## 17. Limitations and Future Improvements

### Current Limitations

- Conversation history is stored only in memory during the current session.
- Older important information may be removed during trimming.
- Full conversation history increases context size over time.
- A fixed message limit does not guarantee a fixed token limit.
- Generated explanations may be lengthy or incomplete.
- LLM-generated factual claims still require verification.

### Future Improvements

- Implement token-based history trimming.
- Summarize older conversation messages.
- Store important learner preferences separately.
- Introduce persistent conversation memory.
- Support multiple independent user sessions.
- Integrate the chatbot into a graphical interface.
- Add factual verification using trusted learning resources after the RAG implementation.

---

## 18. Key Takeaways

- Independent LLM API calls do not automatically retain conversation history.
- Chatbot memory is managed by the application.
- SystemMessage, HumanMessage and AIMessage represent different conversational roles.
- Sending previous messages enables contextual responses.
- Full history preserves information but increases context usage.
- History trimming controls conversation growth but may remove important details.
- A system message should be retained to preserve the chatbot persona.
- Conversation message count and token count are different.
- Information repeated in later messages may temporarily survive trimming.
- A reliable chatbot should acknowledge missing information instead of inventing it.

---

## 19. Experimental Results

[View Day 06 Experimental Screenshots and Observations](day06-results.md)

---

## 20. Learning Resources

- LangChain Messages
- LangChain Short-Term Memory
- Official 14 Days of AI Agents — Day 06 Roadmap

---

**Day 06 Summary:** StudyBuddy evolved into a context-aware Machine Learning chatbot capable of maintaining conversation history, providing interactive explanations, evaluating learner understanding and managing memory through history trimming. The experiments demonstrated the trade-off between context retention and efficient memory management.