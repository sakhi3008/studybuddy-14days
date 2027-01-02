 # 🎓 StudyBuddy

### An AI-powered learning assistant for Machine Learning

*Built in public during the **14 Days of AI Agents** challenge by Indian Data Club × Codebasics.*

![Challenge](https://img.shields.io/badge/Challenge-14%20Days%20of%20AI%20Agents-84cc16?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Progress-blue?style=for-the-badge)
![Focus](https://img.shields.io/badge/Focus-Machine%20Learning-orange?style=for-the-badge)

## 📌 About the Project

StudyBuddy is an AI-powered study assistant designed to make learning Machine Learning more interactive, structured, and accessible.

It aims to help learners understand complex ML concepts, revise key topics, test their knowledge through quizzes and flashcards, and interact with their learning materials using AI.

Throughout this 14-day challenge, StudyBuddy will evolve from a simple LLM-powered assistant into an intelligent AI agent equipped with conversational memory, tool calling, and Retrieval-Augmented Generation (RAG).

## 🎯 Learning Scope

- Machine Learning fundamentals
- Supervised and unsupervised learning
- Regression, classification and clustering
- Data preprocessing and feature engineering
- Model training and evaluation
- Overfitting, underfitting and regularization
- Ensemble learning

## ✨ Planned Features

- 📖 Concept explanations and personalized study assistance
- 📝 Automated summaries and revision notes
- 🃏 AI-generated flashcards
- 🧠 Interactive quizzes and knowledge assessments
- 💬 Conversational chatbot with memory
- 📚 Document-based question answering using RAG
- 🤖 AI agents with tool-calling capabilities

## 🗺️ Challenge Roadmap

| Phase | Days | Focus |
|---|---|---|
| Phase 1 | 1–3 | GenAI fundamentals, LLMs and model exploration |
| Phase 2 | 4–7 | LangChain, prompt engineering, memory and Streamlit |
| Phase 3 | 8–11 | Document processing, embeddings, vector databases and RAG |
| Phase 4 | 12–14 | n8n, AI agents and NVIDIA NIM-powered RAG |

## 🛠️ Planned Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| LLMs | Groq, Gemini, Ollama |
| AI Framework | LangChain |
| Frontend | Streamlit |
| Vector Database | Chroma, Qdrant / Pinecone |
| Workflow Automation | n8n |
| AI Inference | NVIDIA NIM |
| Version Control | Git & GitHub |

## 📂 Repository Structure

```text
studybuddy-14days/
├── data/          # Machine Learning study materials
├── daily/         # Daily learning notes and progress
├── studybuddy/    # Core application modules
├── n8n/           # AI agent workflows
└── README.md      # Project documentation
```

## 🗓️ Daily Progress

| Day | Topic | Status |
|---|---|---|
| [Day 01](Daily/day01/day01.md) | AI vs ML vs DL vs GenAI & AI Agents | ✅ Completed |
| [Day 02](Daily/day02/day02.md) | Setup & First LLM Call | ✅ Completed |
| [Day 03](Daily/day03/day03.md) | Open & Closed Models | ✅ Completed |
| [Day 04](Daily/day04/day04.md) | Prompt Templates & Chains | ✅ Completed |
| [Day 05](Daily/day05/day05.md) | Structured Outputs, Flashcards & Quizzes | ✅ Completed |
| [Day 06](Daily/day06/day06.md) | A Chatbot That Remembers | ✅ Completed |
| [Day 07](Daily/day07/day07.md) | StudyBuddy – Streamlit Web Application | ✅ Completed |
| [Day 08](Daily/day08/day08.md) | Document Loading & Summarization | ✅ Completed |
| [Day 09](Daily/day09/day09.md) | Text Splitting & Embeddings | ✅ Completed |
| [Day 10](Daily/day10/day10.md) | Vector Stores & Retrievers | ✅ Completed |
| [Day 11](Daily/day11/day11.md) | RAG Chatbot with Sources — StudyBuddy v0.2 | ✅ Completed |
| [Day 12](Daily/day12/day12.md) | Introduction to n8n & AI Workflow Automation | ✅ Completed |
| [Day 13](Daily/day13/day13.md) | Building an AI Agent with Memory & Tools — StudyBuddy v0.3 | ✅ Completed |
| Day 14 | Production-Grade RAG with NVIDIA NIM | ⏳ Upcoming |

---

## 🖥️ Application Preview

### 🎓 StudyBuddy v0.1

![StudyBuddy Dashboard](Daily/day07/result_images/final-ui/studybuddy-dashboard.png)

[View Application Screenshots and Results](Daily/day07/day07-results.md)


### 📚 StudyBuddy v0.2 — RAG Chatbot with Sources

StudyBuddy v0.2 introduces Retrieval-Augmented Generation (RAG),
allowing learners to ask questions directly from their indexed
study materials.

#### Key Features

- Semantic search using ChromaDB
- Document-based question answering
- Source citations with page numbers
- Expandable supporting references
- Handling questions outside the knowledge base
- Separate AI Tutor and Ask My Notes modes

#### 📖 Answer with Source Citations

![RAG Answer](Daily/day11/result_images/rag-answer-with-source.png)

#### 🛡️ Handling Out-of-Scope Questions

![Unknown Question](Daily/day11/result_images/rag-unknown-question.png)

[Learning Notes](Daily/day11/day11.md) |
[View Application Screenshots and Results](Daily/day11/day11-results.md)


### 🤖 StudyBuddy v0.3 — AI Agent with Memory & Tools

![StudyBuddy AI Agent Workflow](Daily/day13/result_images/ai-agent-workflow.png)

Built StudyBuddy v0.3, a conversational AI agent capable
of selecting tools automatically and remembering recent
interactions.

- Integrated Groq Chat Model (openai/gpt-oss-20b).
- Configured Simple Memory with a context window of 5.
- Integrated Wikipedia and Calculator tools.
- Tested automatic tool selection across four interactions.
- Analysed query reformulation, tool failures and recovery.
- Evaluated execution latency, token usage and factual accuracy.

**Key learning:** Use fixed workflows for predictable
sequences and AI agents when the next action depends
on the user's request or previous tool results.

[Learning Notes](Daily/day13/day13.md) |
[Experiment Results](Daily/day13/day13-results.md) |
[Workflow JSON](n8n/day13-studybuddy-agent.json)

---

## 🤝 Acknowledgements

This project is part of the **14 Days of AI Agents** challenge, organized by:

- [Indian Data Club](https://www.indiandataclub.com/)
- [Codebasics](https://codebasics.io/)

---

#14DaysOfAIAgents
