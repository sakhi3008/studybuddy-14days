# Day 03 — Open and Closed Models: Groq, Ollama and the LangChain Ecosystem

**Date:** 23 December 2026  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy — Machine Learning Study Assistant

---

## 1. Open-Weight vs Closed Models

Large Language Models can be categorized according to whether
their trained model weights are publicly available.

### Open-Weight Models

Open-weight models provide access to their trained parameters
under specific licences.

Developers can potentially download, run locally, customize
and fine-tune these models, depending on the licence and
available hardware.

**Examples:** Llama, Gemma, GPT-OSS and selected Mistral models.

### Closed Models

Closed models do not publicly release their trained weights.
They are generally accessed through hosted APIs or applications.

**Examples:** GPT series, Gemini and Claude.

### Comparison

| Feature | Open-Weight Models | Closed Models |
|---|---|---|
| Model weights | Available | Not publicly available |
| Local execution | Possible | Generally unavailable |
| Customization | Licence-dependent | Provider-dependent |
| Infrastructure | Local or cloud | Usually provider-hosted |
| Privacy | Greater control when run locally | Depends on provider policies |

Open-weight does not necessarily mean fully open-source.

---

## 2. Groq vs Ollama

### 2.1 Groq

Groq provides cloud-based inference infrastructure for
running supported language models through APIs.

**Advantages:**

- Fast response generation.
- No powerful local GPU required.
- Access to larger language models.
- Easy integration through APIs.

**Limitations:**

- Requires internet access and authentication.
- API usage is subject to rate limits and pricing.
- Data is processed through external infrastructure.

### 2.2 Ollama

Ollama is a platform for downloading and running supported
language models locally on a computer.

**Advantages:**

- Local inference.
- No cloud API key required for local models.
- Can work offline after downloading the model.
- Greater control over local data processing.

**Limitations:**

- Performance depends on available hardware.
- Models require local storage and memory.
- Larger models may be difficult to run on ordinary laptops.

### Comparison

| Parameter | Groq | Ollama (Local) |
|---|---|---|
| Inference | Cloud | Local |
| Internet | Required | Not required after model download |
| API key | Required | Not required |
| Hardware | Provider infrastructure | User's computer |
| Cost | Free-tier limits or paid usage | Local hardware and electricity |
| Privacy | Cloud processing | Local processing |

Groq and Ollama are model-serving platforms, not individual
language models.

---

## 3. Model Comparison Parameters

Selecting an LLM involves evaluating multiple factors.

### Response Quality

Measures the accuracy, clarity, relevance and completeness
of generated answers.

### Response Time

Measures how long a model takes to generate and return
a response.

### Model Size

The number of trained parameters in a model.

For example:

- 1B = approximately 1 billion parameters
- 20B = approximately 20 billion parameters
- 120B = approximately 120 billion parameters

A larger model does not automatically provide better
answers for every task.

### Context Window

The amount of tokenized information a model can consider
during an interaction.

### Cost and Rate Limits

Cloud services may impose limits on requests and token usage.
Local models require computing resources, storage and electricity.

### Selection Criteria

| Criterion | Evaluation |
|---|---|
| Quality | Accuracy and usefulness |
| Speed | Response generation time |
| Cost | API or local computing expense |
| Context window | Amount of information supported |
| Privacy | Where information is processed |
| Hardware | Computing and memory requirements |
| Rate limits | Permitted API usage |

---

## 4. LangChain Ecosystem

### 4.1 LangChain Core

`langchain-core` provides foundational abstractions and
interfaces for messages, models, prompts and runnable components.

### 4.2 LangChain

LangChain enables developers to integrate language models
with prompts, tools, workflows and other application components.

### 4.3 Integration Packages

Integration packages connect LangChain to specific providers
and technologies.

| Package | Purpose |
|---|---|
| `langchain-groq` | Integrates Groq-hosted models |
| `langchain-ollama` | Integrates Ollama models |
| `langchain-core` | Provides common interfaces |

### 4.4 LangGraph

LangGraph provides infrastructure for building stateful
AI workflows and agents.

It represents workflows using nodes, edges and shared state,
allowing greater control over execution and decision-making.

### 4.5 LangSmith

LangSmith is a platform for tracing, debugging, monitoring
and evaluating LLM-powered applications.

### Ecosystem Summary

| Component | Primary Purpose |
|---|---|
| LangChain Core | Fundamental abstractions |
| LangChain | AI application development |
| Integration packages | Model and service connectivity |
| LangGraph | Stateful workflow orchestration |
| LangSmith | Observability and evaluation |

---

## 5. Why Use LangChain?

LangChain provides a common interface for interacting
with different model providers.

This allows an application to switch between language
models without changing its core application logic.

For StudyBuddy, this means supporting both cloud-based
and locally hosted language models through one reusable
`get_llm()` function.

```mermaid
flowchart TD
    A[StudyBuddy] --> B[get_llm]
    B --> C{LLM_PROVIDER}
    C -->|groq| D[Groq Cloud]
    C -->|ollama| E[Ollama Local]
    D --> F[GPT-OSS]
    E --> G[Llama 3.2]
```

---

## 6. Practical Implementation — Ollama Setup

### Installation Verification

```powershell
ollama --version
```

**Installed version:** 0.40.25

### Downloading the Local Model

```powershell
ollama pull llama3.2:1b
```

### Running the Model

```powershell
ollama run llama3.2:1b
```

### Listing Installed Models

```powershell
ollama list
```

| Model | Downloaded Size |
|---|---:|
| Llama 3.2 1B | 1.3 GB |

### First Local LLM Response

**Prompt:**

> What is Machine Learning? Explain with a simple example.

The model successfully explained Machine Learning using
animal recognition and a prediction example.

**Observation:** The model generated responses locally without
requiring a Groq API key.

---

## 7. StudyBuddy — Multi-Provider Integration

The existing `get_llm()` function was updated to support
both Groq and Ollama.

### Additional Dependency

```powershell
python -m pip install langchain-ollama
```

### Environment Configuration

```dotenv
GROQ_API_KEY=
LLM_PROVIDER=groq
GROQ_MODEL=openai/gpt-oss-20b
OLLAMA_MODEL=llama3.2:1b
```

The actual API key remains securely stored in the local
`.env` file and is not committed to GitHub.

### Model Switching

```python
from studybuddy.llm import get_llm

cloud_model = get_llm(provider="groq")

local_model = get_llm(provider="ollama")
```

Both providers were tested successfully.

**Key Learning:** StudyBuddy can now support different
language model providers without modifying its core
application logic.

**Implementation:** [llm.py](../studybuddy/llm.py)

---

## 8. Practical Experiment — Model Comparison

### Objective

Compare three language models using the same three prompts
and evaluate their response times and answer quality.

### Models Tested

| Model | Provider | Parameters |
|---|---|---:|
| GPT-OSS 120B | Groq | 120B |
| GPT-OSS 20B | Groq | 20B |
| Llama 3.2 1B | Ollama | 1B |

**Temperature:** 0.3

### Questions

1. What is Machine Learning? Explain in three simple sentences.
2. What is the difference between supervised and unsupervised learning?
3. A machine learning model achieves 98% training accuracy and
   64% test accuracy. What could be the problem and how would
   you solve it?

### Response Time Measurement

Python's `time.perf_counter()` was used to measure the
elapsed time for each model invocation.

```python
start = time.perf_counter()

response = llm.invoke(messages)

elapsed = time.perf_counter() - start
```

**Implementation:** [day03_experiments.py](../studybuddy/day03_experiments.py)

### Execution

```powershell
python -m studybuddy.day03_experiments
```

---

## 9. Experimental Results

### 9.1 Response Time Comparison

| Model | Q1 | Q2 | Q3 | Average Time |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 1.03s | 1.25s | 1.79s | 1.36s |
| GPT-OSS 20B | 0.87s | 0.62s | 1.33s | 0.94s |
| Llama 3.2 1B | 11.77s | 18.73s | 42.25s | 24.25s |

GPT-OSS 20B was the fastest model in all three tests.

The local Llama model took substantially longer on
the available laptop hardware.

### 9.2 Quality Evaluation Criteria

| Score | Description |
|---:|---|
| 5 | Accurate, complete and clear |
| 4 | Correct with minor limitations |
| 3 | Partially correct with notable limitations |
| 2 | Significant inaccuracies |
| 1 | Incorrect or irrelevant |

The scores are based on a qualitative review of the
generated responses, not an automated evaluation.

### 9.3 Answer Quality Comparison

| Model | Q1 | Q2 | Q3 | Average Quality |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 4 | 5 | 4 | 4.33/5 |
| GPT-OSS 20B | 4 | 5 | 4 | 4.33/5 |
| Llama 3.2 1B | 4 | 4 | 3 | 3.67/5 |

### 9.4 Individual Model Observations

#### GPT-OSS 120B

- Generated detailed and well-structured explanations.
- Provided comprehensive comparisons and solutions.
- Correctly identified likely overfitting in Question 3.
- Some technical statements required further qualification.

#### GPT-OSS 20B

- Achieved the lowest response time.
- Generated clear and structured explanations.
- Provided practical recommendations and a neural network example.
- Occasionally expressed conclusions more confidently than warranted.
- Offered a good balance of speed and answer quality.

#### Llama 3.2 1B

- Successfully answered all three questions locally.
- Explained foundational concepts effectively.
- Required significantly more response time.
- Produced technical inaccuracies in the more complex question.

**Experimental Evidence:** [View complete experimental results](day03-results.md)

---

## 10. Hallucination and Accuracy Check

During Question 3, Llama 3.2 1B generated a Random Forest
example and incorrectly claimed it used L1 regularization.

```python
RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    min_samples_split=2,
    min_samples_leaf=1
)
```

**Correction:** The parameters constrain tree complexity
but do not implement L1 regularization.

The model also suggested that supervised learning is generally
faster and more accurate than unsupervised learning, which
cannot be generalized across different tasks.

**Verification Source:**
[Scikit-learn RandomForestClassifier Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)

**Key Learning:** Even technically convincing AI-generated
answers and code must be verified.

---

## 11. Model Selection for StudyBuddy

**Selected default model:** `openai/gpt-oss-20b`

### Reasons

- Fastest measured average response time of 0.94 seconds.
- Good explanation quality for Machine Learning concepts.
- Suitable for interactive learning and quiz generation.
- Successfully integrated with the existing Groq API.

Ollama remains available as an alternative for local
and offline learning.

### Limitations of the Experiment

- Only three questions were evaluated per model.
- Quality scores are subjective.
- Network latency and local hardware affect response times.
- Model loading and generated response length may differ.

Therefore, these results describe this experiment rather
than universal model performance.

---

## 💡 Key Takeaways

- Open-weight and closed models differ in weight accessibility.
- Groq supports cloud-based inference, while Ollama supports
  local inference.
- Larger models are not necessarily faster or better for every task.
- Model selection requires balancing quality, speed, cost and privacy.
- LangChain simplifies switching between different model providers.
- LLM-generated technical information requires validation.

---

## 📚 Learning Resources

- [Ollama Documentation](https://docs.ollama.com/)
- [Groq Supported Models](https://console.groq.com/docs/models)
- [LangChain Documentation](https://docs.langchain.com/)
- [LangGraph Overview](https://docs.langchain.com/oss/python/langgraph/overview)

---

**Day 03 / 14 — #14DaysOfAIAgents**