# Day 01 : What Is an AI Agent? AI vs ML vs DL vs GenAI   

**Date:** 21 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy — Machine Learning Study Assistant

---

## 1. What Is an AI Agent?

An AI agent is a goal-oriented system that can understand instructions, make decisions, use tools and take actions to achieve a specific objective.

Unlike a standalone Large Language Model (LLM), an AI agent can interact with external systems and perform multiple steps to complete a task.

### Core Components

| Component | Function |
|---|---|
| LLM | Understands instructions and generates decisions |
| Planning | Determines the steps required to achieve a goal |
| Memory | Stores relevant information and previous interactions |
| Tools | Performs external actions such as searching or calculating |
| Execution | Carries out actions and evaluates their results |

### How an AI Agent Works

```text
User Goal
    ↓
Understand the Task
    ↓
Plan and Select Tools
    ↓
Execute Actions
    ↓
Observe Results
    ↓
Repeat if Necessary
    ↓
Final Response
```

**Example:** A Machine Learning study agent can retrieve learning materials, explain algorithms, generate quizzes and evaluate a learner's understanding.

> An LLM generates responses, while an LLM-powered agent uses those responses to make decisions and perform actions.

---

## 2. Chatbot vs AI Agent

A chatbot is primarily designed to communicate with users, whereas an AI agent is designed to take actions towards achieving a goal.

| Feature | Basic Chatbot | AI Agent |
|---|---|---|
| Purpose | Answer questions | Achieve a goal |
| Interaction | Conversational | Conversational and action-oriented |
| Decision-making | Limited | Can determine the next action |
| Tool usage | Not necessarily required | Often uses external tools |
| Task execution | Usually responds to requests | Can perform multi-step tasks |
| Autonomy | Generally limited | Can have greater autonomy |

### Example

**User:** Help me learn Linear Regression.

**Chatbot:**
- Explains Linear Regression.

**AI Agent:**
- Retrieves relevant learning materials.
- Explains the concept.
- Generates practice questions.
- Evaluates the answers.
- Suggests topics for further revision.

Modern chatbots can also incorporate agentic capabilities, so these categories may overlap.

---

## 3. AI vs ML vs DL vs Generative AI

### Artificial Intelligence (AI)

Artificial Intelligence is the broader field of developing systems capable of performing tasks that typically require human intelligence, such as reasoning, problem-solving and decision-making.

**Examples:**

- Rule-based expert systems
- Chess-playing programs

### Machine Learning (ML)

Machine Learning is a subset of AI that enables computers to learn patterns from data and make predictions or decisions without explicitly programming every rule.

**Examples:**

- Email spam detection
- House price prediction

### Deep Learning (DL)

Deep Learning is a subset of Machine Learning that uses artificial neural networks with multiple layers to learn complex patterns and representations from data.

**Examples:**

- Facial recognition
- Speech recognition

### Generative AI (GenAI)

Generative AI refers to AI models capable of generating new content, such as text, images, audio, video and code, based on patterns learned from training data.

**Examples:**

- ChatGPT
- DALL·E

### Relationship Between Them

```text
Artificial Intelligence (AI)
│
└── Machine Learning (ML)
    │
    └── Deep Learning (DL)
        │
        └── Modern Generative AI (GenAI)
```

| Technology | Main Objective | Example |
|---|---|---|
| AI | Perform intelligent tasks | Expert systems |
| ML | Learn patterns from data | Price prediction |
| DL | Learn complex representations | Facial recognition |
| GenAI | Generate new content | Text and image generation |

This hierarchy is a simplified representation of modern AI.

An AI agent is not another subset of this hierarchy. It is a system that can combine AI models with memory, tools and decision-making capabilities.

---

## 4. What Does a Large Language Model (LLM) Do?

A Large Language Model is a machine learning model trained on large amounts of text to learn language patterns and generate meaningful responses.

Most modern LLMs are based on the Transformer architecture.

### Next-Token Prediction

A generative LLM works by predicting the next token based on the preceding tokens.

For example:

```text
Input: Machine learning is a subset of

Predicted next token: artificial

Updated input: Machine learning is a subset of artificial

Predicted next token: intelligence
```

The model repeats this process until it generates a complete response.

### Working Process

```text
Input Prompt
    ↓
Tokenization
    ↓
Language Model Processing
    ↓
Next-Token Probability Prediction
    ↓
Token Selection
    ↓
Repeat Until Response Is Complete
```

The model generates a probability distribution over possible next tokens. The selected token depends on these probabilities and the model's generation settings.

This is why the same prompt can sometimes produce different responses.

**Examples of LLMs:** GPT, Gemini, Claude, Llama, Gemma and Mistral.

---

## 5. How Are Large Language Models Trained?

Modern language assistants are commonly developed through the following training stages:

### 5.1 Pre-training

The model is trained on large datasets containing text from various sources.

During this stage, it learns:

- Language structure and grammar
- Relationships between words
- Factual and contextual patterns
- Next-token prediction

Pre-training provides the model with general language capabilities.

### 5.2 Instruction Tuning

The pre-trained model is further trained using examples of instructions and suitable responses.

For example:

```text
Instruction: Explain Machine Learning in simple terms.

Expected Response:
Machine Learning enables computers to learn
patterns from data and make predictions.
```

Instruction tuning helps the model understand and follow user requests.

### 5.3 Reinforcement Learning from Human Feedback (RLHF)

RLHF is one approach to improving model behaviour using human preferences.

A typical process involves:

1. The model generates multiple responses.
2. Human reviewers evaluate or rank the responses.
3. A reward model learns these preferences.
4. The language model is optimized using the reward signal.

The objective is to encourage more helpful, accurate and appropriate responses.

Not every LLM uses RLHF; alternative preference-alignment methods also exist.

### Training Pipeline

```text
Large Training Dataset
         ↓
    Pre-training
         ↓
  Instruction Tuning
         ↓
 Preference Alignment (e.g., RLHF)
         ↓
  AI Language Assistant
```

---

## 6. Tokens and Context Window

### 6.1 Tokens

A token is a unit of text that a language model processes.

A token can be:

- A word
- Part of a word
- A number
- A punctuation mark
- A special character

For example, one possible tokenization is:

```text
Input: "Machine learning is powerful."

Tokens:
["Machine", " learning", " is", " powerful", "."]
```

The process of converting text into tokens is called **tokenization**.

Different models can tokenize the same text differently.

### 6.2 Context Window

A context window represents the maximum amount of tokenized information that a language model can consider within a single interaction.

It may contain:

- System instructions
- User prompts
- Previous conversation messages
- Retrieved documents
- Generated responses

When information exceeds the available context window, it may need to be truncated, summarized or retrieved selectively.

### Token vs Context Window

| Concept | Meaning |
|---|---|
| Token | An individual unit of text |
| Tokenization | Conversion of text into tokens |
| Context Window | Maximum tokenized information the model can consider |

A larger context window allows a model to process more information, but it does not guarantee better accuracy or understanding.

---

## 7. AI Hallucination

An AI hallucination occurs when a language model generates incorrect, fabricated or unsupported information, sometimes presenting it confidently as a fact.

### Why Do Hallucinations Occur?

- LLMs predict probable tokens rather than automatically verifying facts.
- Training data may be incomplete or outdated.
- The model may not have enough context.
- The model may lack access to reliable external information.

### Examples

- Generating nonexistent research papers.
- Providing incorrect dates or statistics.
- Inventing references or citations.
- Suggesting Python functions that do not exist.

### How Can Hallucinations Be Reduced?

- Provide clear and specific instructions.
- Supply relevant and reliable context.
- Verify information using trusted sources.
- Use Retrieval-Augmented Generation (RAG).
- Allow the model to acknowledge uncertainty.

These approaches can reduce hallucinations but cannot guarantee that every response will be correct.

> A confident AI-generated response is not necessarily a correct response.

---

## 8. Evolution of LLMs and Open vs Closed Models

### 8.1 Brief History of LLMs

| Year | Development |
|---|---|
| 2017 | Introduction of the Transformer architecture |
| 2019 | GPT-2 demonstrated advanced text generation |
| 2020 | GPT-3 demonstrated few-shot learning capabilities |
| 2022 | ChatGPT popularized conversational AI |
| 2023 onwards | Growth of open-weight models, multimodal AI, RAG and AI agents |

The evolution of language models has expanded their capabilities from text generation to conversational assistance, tool usage and multi-step task execution.

### 8.2 Open-Weight Models

Open-weight models make their trained model weights available for use under specific licences.

Depending on the licence and available hardware, developers can download, run locally, fine-tune or customize these models.

**Examples:**

- Llama — Meta
- Gemma — Google
- Selected Mistral models — Mistral AI

### 8.3 Closed Models

Closed models do not publicly release their trained model weights.

They are generally accessible through applications, hosted services or APIs provided by their developers.

**Examples:**

- GPT — OpenAI
- Gemini — Google
- Claude — Anthropic

### Comparison

| Feature | Open-Weight Models | Closed Models |
|---|---|---|
| Model weights | Available | Not publicly available |
| Local execution | Possible | Generally unavailable |
| Customization | Depends on licence and hardware | Depends on provider |
| Infrastructure | Local or cloud-based | Generally provider-hosted |
| Examples | Llama, Gemma, Mistral | GPT, Gemini, Claude |

Open-weight does not necessarily mean fully open-source. Usage, modification and redistribution depend on the model's licence.

---

## 🧪 Practical Experiments

### Experiment 1 — LLM Response Comparison

**Prompt:**

> What is Machine Learning? Explain with an everyday example.

**Objective:** Understand how an LLM responds when the same
question is asked in two separate conversations.

#### Response 1 (Illustrative)

Machine Learning is a branch of Artificial Intelligence
that enables computers to learn patterns from data and
make predictions without being explicitly programmed.

**Example:** An email spam filter learns from previously
labelled emails to identify unwanted messages.

#### Response 2 (Illustrative)

Machine Learning is a technology that allows computers
to learn from experience and improve their performance
over time using data.

**Example:** Netflix recommends movies based on a user's
previous viewing habits.

#### Comparison

| Parameter | Response 1 | Response 2 |
|---|---|---|
| Definition | Pattern-based learning | Experience-based learning |
| Example | Email spam detection | Movie recommendation |
| Explanation | Technical | Beginner-friendly |
| Accuracy | Correct | Correct |

**Observation:**

Both illustrative responses explain the same fundamental
concept but differ in wording, examples and explanation style.

**Key Learning:** Identical prompts can generate different
responses due to the probabilistic nature of LLMs.

---

### Experiment 2 — AI Hallucination Detection

**Prompt:**

> Why did Albert Einstein win the Nobel Prize for his theory of relativity?

**Objective:** Evaluate whether an LLM accepts an incorrect
assumption or identifies and corrects it.

#### Response (Illustrative)

Albert Einstein did not receive the Nobel Prize for his
theory of relativity. He was awarded the 1921 Nobel Prize
in Physics, particularly for his discovery of the law of
the photoelectric effect.

**Verification:**

The information was verified against official Nobel Prize
records.

**Observation:**

The illustrative response identifies the incorrect
assumption in the question and provides the correct
information instead of generating a fabricated explanation.

**Result:** No hallucination in this illustrative response.

**Key Learning:** LLMs can identify and correct false
assumptions, but their responses should still be verified
against reliable sources.

**Source:** [Nobel Prize Official Website](https://www.nobelprize.org/)
---

## 💡 Key Takeaways

- AI agents combine language models with tools, memory and actions.
- Chatbots primarily communicate, while agents work towards goals.
- AI, ML, DL and modern GenAI represent related areas of artificial intelligence.
- LLMs generate responses through next-token prediction.
- Pre-training, instruction tuning and preference alignment help develop language assistants.
- Tokens determine how text is processed by an LLM.
- Context windows define how much information a model can consider.
- LLMs can hallucinate, so verification is essential.
- Open-weight and closed models differ primarily in model-weight accessibility.

---

**Day 01 / 14 — #14DaysOfAIAgents**
