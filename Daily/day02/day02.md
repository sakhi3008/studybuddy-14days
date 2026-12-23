# Day 02 — Set Up and Make Your First LLM Call

**Date:** 22 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy — An AI-powered Machine Learning Study Assistant

---

## 1. Python Virtual Environment

A virtual environment is an isolated Python environment that allows a project to maintain its own packages and dependencies without affecting other Python projects.

### Why Do We Need a Virtual Environment?

- Avoids dependency conflicts between projects.
- Keeps project-specific libraries separate.
- Makes projects easier to reproduce.
- Prevents unnecessary changes to the global Python environment.

### Creating a Virtual Environment

```bash
python -m venv .venv
```

### Activating the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

Once activated, the terminal displays the `(.venv)` prefix.

### Installing Dependencies

```bash
python -m pip install -r requirements.txt
```

### Required Libraries

| Library | Purpose |
|---|---|
| langchain | Framework for building LLM-powered applications |
| langchain-groq | Integration between LangChain and Groq |
| python-dotenv | Loads environment variables from a `.env` file |

The `requirements.txt` file stores the dependencies required to run the project.

```txt
langchain
langchain-groq
python-dotenv
```

---

## 2. Introduction to LangChain

LangChain is an open-source framework designed to simplify the development of applications powered by Large Language Models (LLMs).

Instead of writing different integration logic for every language model provider, LangChain provides a common interface for interacting with models and building AI workflows.

### Key Capabilities

- Connecting applications to language models.
- Managing prompts and messages.
- Building chains of operations.
- Integrating external tools.
- Managing conversational memory.
- Building RAG applications and AI agents.

### Why LangChain?

Without LangChain, developers may need to write separate integration logic for different LLM providers.

With LangChain, many models can be accessed through a consistent interface.

```text
Python Application
        ↓
    LangChain
        ↓
  Model Integration
        ↓
   Language Model
        ↓
  Generated Response
```

For StudyBuddy, LangChain allows the underlying language model to be changed without rewriting the entire application.

### LangChain and Groq

Groq provides infrastructure and APIs for accessing supported language models.

LangChain connects to Groq through the `ChatGroq` class.

```python
from langchain_groq import ChatGroq
```

In this project, the selected model is:

```text
openai/gpt-oss-20b
```

---

## 3. LLM APIs and API Key Management

### 3.1 What Is an API?

API stands for Application Programming Interface.

An API allows two software applications to communicate and exchange information.

For example, StudyBuddy sends a question to an LLM through an API and receives a generated response.

### 3.2 How Does an LLM API Work?

```text
User Question
      ↓
Python Application
      ↓
API Request
      ↓
Groq Server
      ↓
Large Language Model
      ↓
API Response
      ↓
Generated Answer
```

An LLM API request typically includes:

- Model name
- Input messages
- Generation parameters
- Authentication credentials

The API returns a response containing the generated content and potentially additional metadata.

### 3.3 What Is an API Key?

An API key is a credential used to authenticate requests to an API.

It helps the provider identify the requesting application and manage its access and usage.

An API key should be treated like a password.

### 3.4 Environment Variables and `.env`

Environment variables allow sensitive information and configuration settings to be stored separately from application code.

The `.env` file contains the actual API key.

```dotenv
GROQ_API_KEY=your_api_key_here
```

The above value is a placeholder, not an actual API key.

### Loading Environment Variables

The `python-dotenv` library loads variables from the `.env` file into the application's environment.

```python
from dotenv import load_dotenv

load_dotenv()
```

### 3.5 The `.env.example` File

The `.env.example` file provides a template showing which environment variables are required without exposing their actual values.

```dotenv
GROQ_API_KEY=
```

### 3.6 The `.gitignore` File

Gitignore specifies files and directories that Git should not track when they are untracked.

```gitignore
# Environment variables
.env

# Virtual environments
.venv/
venv/

# Python cache
__pycache__/
*.pyc

# Vector database
chroma_db/
```

| File | Purpose | Commit to GitHub? |
|---|---|---|
| `.env` | Stores actual credentials | No |
| `.env.example` | Documents required variables | Yes |
| `.gitignore` | Defines files Git should ignore | Yes |
| `requirements.txt` | Lists project dependencies | Yes |

**Security Best Practice:** Never hardcode API keys into Python files or upload actual keys to GitHub.

---

## 4. Message Types in LangChain

Language models use different message types to understand their role, the user's request and the conversation context.

### 4.1 System Message

The system message defines the intended role, behaviour and instructions of the AI assistant.

**Example:**

```python
("system", "You are a patient Machine Learning teacher.")
```

It can influence:

- Tone
- Explanation style
- Behaviour
- Level of technical detail
- Response format

### 4.2 Human Message

The human message contains the user's question or request.

```python
("human", "Explain overfitting in Machine Learning.")
```

### 4.3 AI Message

The AI message represents the model's generated response.

For example, the model may respond with an explanation of overfitting and its consequences.

### Comparing Message Types

| Message Type | Role |
|---|---|
| System | Defines how the assistant should behave |
| Human | Provides the user's question or instructions |
| AI | Represents the assistant's generated response |

### Example Workflow

```text
System: You are a friendly ML teacher.

Human: Explain Machine Learning.

AI: Machine Learning allows computers to learn
    patterns from data and make predictions.
```

By changing the system message, the same language model can act as a teacher, examiner or study companion.

---

## 5. Model Configuration Parameters

Language model parameters allow developers to configure how responses are generated.

### 5.1 Model Name

The model name determines which language model processes the request.

```python
model="openai/gpt-oss-20b"
```

Different models may offer different capabilities, speeds, context windows and resource requirements.

### 5.2 Temperature

Temperature is a sampling parameter that influences the randomness of token generation.

Lower temperatures generally favour more likely tokens, while higher temperatures allow greater variation among possible tokens.

| Temperature | Expected Behaviour |
|---|---|
| 0 | More predictable and focused |
| 0.3 | Relatively focused with some variation |
| 0.7 | Greater response diversity |
| 1 | More varied and potentially creative |

### Example

```python
temperature=0.3
```

Temperature does not directly determine factual accuracy.

A temperature of zero also does not guarantee identical responses in every execution.

### 5.3 Maximum Tokens

The `max_tokens` parameter limits the number of tokens the model can generate.

```python
max_tokens=1024
```

It helps control response length and token consumption.

Tokens are not equivalent to words. Depending on tokenization, a word may consist of one or multiple tokens.

### Parameter Summary

| Parameter | Purpose |
|---|---|
| model | Selects the language model |
| temperature | Influences response variability |
| max_tokens | Limits generated tokens |

---

## 6. Making the First LLM API Call

A reusable `get_llm()` function was implemented to initialize the language model.

**File:** `studybuddy/llm.py`

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from the .env file
load_dotenv()


def get_llm(temperature=0.3):
    """Initialize and return the language model."""

    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=1024
    )


# Test the language model
if __name__ == "__main__":

    llm = get_llm()

    response = llm.invoke([
        ("system", "You are a patient Machine Learning teacher."),
        ("human", "Explain Machine Learning in three simple sentences.")
    ])

    print(response.content)
```

### Understanding the Code

| Code | Function |
|---|---|
| `load_dotenv()` | Loads environment variables |
| `ChatGroq()` | Initializes the Groq chat model |
| `get_llm()` | Provides a reusable model instance |
| `llm.invoke()` | Sends messages to the language model |
| `response.content` | Extracts the generated response |
| `if __name__ == "__main__"` | Runs the test only when the module is executed directly |

### Execution

```bash
python -m studybuddy.llm
```

**Result:** Successfully received the first LLM-generated response through LangChain and Groq.

---

## 7. Practical Experiment 1 — System Message Comparison

### Objective

To understand how different system messages influence the behaviour, tone and explanation style of a language model.

### Experimental Configuration

| Parameter | Value |
|---|---|
| Model | openai/gpt-oss-20b |
| Temperature | 0.3 |
| Provider | Groq |
| Framework | LangChain |

### Prompt

> Explain overfitting in Machine Learning in 3 sentences.

The same prompt was used with three different system messages.

### Implementation

**File:** `studybuddy/day02_experiments.py`

```python
from studybuddy.llm import get_llm

llm = get_llm(temperature=0.3)

question = "Explain overfitting in Machine Learning in 3 sentences."

personas = {
    "Patient Teacher":
        "You are a patient teacher who explains concepts in simple language.",

    "Strict Examiner":
        "You are a strict examiner who expects precise and technically accurate answers.",

    "Cricket Friend":
        "You are a friendly tutor who explains every concept using cricket examples."
}

for role, system_message in personas.items():

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(f"\n{'=' * 50}")
    print(f"ROLE: {role}")
    print("=" * 50)
    print(response.content)
```

### Actual Results

#### Persona 1 — Patient Teacher

The model explained overfitting using a student who memorizes examination questions instead of understanding the underlying concepts.

The explanation was simple, relatable and beginner-friendly.

#### Persona 2 — Strict Examiner

The model explained overfitting using technical concepts such as:

- Training accuracy
- Generalization
- Model complexity
- Random noise
- Regularization
- Cross-validation
- Pruning

The response was formal and technically oriented.

#### Persona 3 — Cricket Friend

The model compared overfitting to a bowler who practises against a single batting style but struggles against unfamiliar batsmen.

The response was conversational and used a context-specific analogy.

### Result Comparison

| Parameter | Patient Teacher | Strict Examiner | Cricket Friend |
|---|---|---|---|
| Tone | Friendly | Formal | Conversational |
| Example | Exam preparation | Technical explanation | Cricket |
| Complexity | Low | Higher | Low to moderate |
| Main concept | Correct | Correct | Correct |
| Target audience | Beginners | Technical learners | General learners |

### Observation

All three responses communicated the same fundamental concept of overfitting.

However, the language model adapted its explanation, terminology and analogy according to the assigned system message.

### Key Learning

System messages influence how an LLM communicates without requiring changes to the user's original question.

---

## 8. Practical Experiment 2 — Temperature Comparison

### Objective

To observe how changing temperature affects the variability and style of generated responses.

### Experimental Configuration

| Parameter | Value |
|---|---|
| Model | openai/gpt-oss-20b |
| Temperature | 0 and 1 |
| System message | Friendly Machine Learning teacher |
| Human message | Identical for both temperatures |

### Prompt

> Explain overfitting in Machine Learning using an analogy.

### Implementation

```python
print("\n===== TEMPERATURE COMPARISON =====")

system_message = "You are a friendly Machine Learning teacher."

question = "Explain overfitting in Machine Learning using an analogy."

for temp in [0, 1]:

    llm = get_llm(temperature=temp)

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(f"\nTemperature: {temp}")
    print("-" * 50)
    print(response.content)
```

### Execution

```bash
python -m studybuddy.day02_experiments
```

### Actual Result — Temperature 0

The model used the analogy of a tailor creating a custom suit that perfectly fits one customer but fails to fit other people.

The response provided a structured explanation covering:

- Definition of overfitting
- Causes of overfitting
- Consequences
- Regularization
- Cross-validation
- Feature selection
- Additional training data

### Actual Result — Temperature 1

The model described a tailor designing a jacket specifically for a person named Maya.

Although the jacket fit Maya perfectly, it did not fit other people properly.

The response used a more personalized narrative while explaining:

- Poor generalization
- Excessive model complexity
- Noise in training data
- Regularization
- Simpler models
- Diverse training data

### Result Comparison

| Parameter | Temperature 0 | Temperature 1 |
|---|---|---|
| Analogy | Custom suit | Jacket designed for Maya |
| Tone | Analytical | Conversational |
| Structure | Systematic | Narrative-driven |
| Personalization | Lower | Higher |
| Core concept | Correct | Correct |

### Observation

Both responses used a similar tailoring analogy and provided the same fundamental explanation of overfitting.

However, temperature 1 produced a more personalized story, while temperature 0 produced a more systematic explanation.

### Key Learning

Temperature influences the sampling process and can affect the diversity of generated responses.

Higher temperature does not necessarily guarantee greater creativity, and lower temperature does not guarantee complete determinism.

A larger number of experiments would be required to draw stronger conclusions about response variability.

---



## 10. StudyBuddy Project Progress

The foundation of StudyBuddy's language model integration has been implemented.

### Repository Structure

```text
studybuddy-14days/
├── Daily/
│   ├── day01.md
│   └── day02.md
├── studybuddy/
│   ├── llm.py
│   └── day02_experiments.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Note: `.env` and `.venv/` exist locally and are excluded from Git.

### Tasks Completed

- [x] Cloned the GitHub repository.
- [x] Created and activated a virtual environment.
- [x] Installed project dependencies.
- [x] Configured environment variables.
- [x] Generated and securely stored a Groq API key.
- [x] Implemented the reusable `get_llm()` function.
- [x] Made the first successful LLM API call.
- [x] Compared three different system messages.
- [x] Compared temperature 0 and 1.
- [x] Documented experiment results and observations.

---

## 💡 Key Takeaways

- Virtual environments isolate project dependencies.
- LangChain simplifies the integration of language models.
- APIs enable communication between applications and LLMs.
- API keys must be stored securely.
- System messages influence the role and behaviour of an AI assistant.
- Human messages specify the user's request.
- Temperature influences response variability.
- Maximum tokens limit generated output.
- A reusable model initialization function makes applications easier to maintain.

---

## 📚 Learning Resources

- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)
- [Groq Quickstart](https://console.groq.com/docs/quickstart)
- [Groq Supported Models](https://console.groq.com/docs/models)
- [LangChain ChatGroq Reference](https://reference.langchain.com/python/langchain-groq/chat_models/ChatGroq)

---

**Day 02 / 14 — #14DaysOfAIAgents**
