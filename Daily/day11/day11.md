# Day 11 · Build a RAG chatbot with sources

**StudyBuddy v0.2 · 31 December 2026 · Indian Data Club × Codebasics**

[Experiment results and screenshots](day11-results.md) · [RAG code](../../studybuddy/rag.py) · [Streamlit app](../../app.py)

## What I built

I added **Ask My Notes** to StudyBuddy. A learner can ask a question, read the answer and expand the passages behind it. When the notes do not cover the question, StudyBuddy should say “I don't know from these notes.”

The clearest test was asking both modes for the capital of Australia. AI Tutor answered Canberra. Ask My Notes declined because my machine learning material did not contain that answer.

## Concepts I learned

| Concept | What it means in StudyBuddy |
|---|---|
| Closed-book answering | AI Tutor uses the model’s existing knowledge and recent chat history. |
| Open-book answering | Ask My Notes searches my saved documents before generating an answer. |
| Retrieval | The retriever compares the question’s embedding with stored vectors to find passages with similar meanings. |
| Augmentation | The prompt includes the question and numbered passages so the model can read them together. |
| Generation | The model writes an answer with citations or says the evidence is insufficient. |
| Grounding | Each factual claim should be supported by the cited text. A relevant passage can still leave part of a question unanswered. |

## How the workflow fits together

```mermaid
flowchart TD
    A[Question] --> B{Chat mode}
    B -->|AI Tutor| C[Recent chat and model knowledge]
    C --> D[Tutor response]
    B -->|Ask My Notes| E[Embed the question]
    E --> F[Search Chroma for six passages]
    F --> G[Number passages and build prompt]
    G --> H{Can the model answer from the excerpts?}
    H -->|Yes| I[Check citation IDs]
    I -->|Valid| J[Show answer and expandable evidence]
    I -->|Invalid| K[Retry once or report an error]
    H -->|No| L[Show refusal without sources]
```

The model judges whether the passages answer the question. The code checks the response format. I checked the actual claims by reading the passages.

## Steps I followed

### 1. Reuse the Day 10 knowledge base

In [kb.py](../../studybuddy/kb.py), the existing Chroma collection held 40 chunks from 12 PDF pages and one text file. The splitter used a 1,000-character limit and a target overlap of 200 characters. The MiniLM model produced 384-dimensional embeddings.

In [rag.py](../../studybuddy/rag.py), I reused the retriever. The code snippets below show the key parts of the implementation.

```python
@lru_cache(maxsize=1)
def notes_retriever():
    return get_retriever(k=6, search_type="similarity")
```

The Day 10 Halley test found the annuity pricing passage at rank six. Using six passages made that evidence available. The cache reuses the retriever within the running process. Chroma keeps the indexed documents on disk between runs.

### 2. Number the retrieved passages

```python
docs = notes_retriever().invoke(question)
```

```python
def format_docs(docs):
    return "\\n\\n".join(
        f"[{i}] {source_label(doc)}\\n{doc.page_content}"
        for i, doc in enumerate(docs, 1)
    )
```

Each number identifies one passage for the current question. For example, `[6]` in the Halley answer pointed to **page 2**. The PDF loader counts pages from zero, so the display adds one. A plain text file has no page number.

### 3. Give the model evidence and instructions

I used a system prompt to restrict answers to the supplied excerpts, preserve conditions, cite evidence and avoid inventing details. I passed the question and formatted excerpts together.

```python
chain = rag_prompt | get_llm(temperature=0, max_tokens=4096)
inputs = {"context": format_docs(docs), "question": question}
response = chain.invoke(inputs)
```

I kept the model response object so the code could inspect its finish reason. A response cut off by the token limit should be retried.

### 4. Validate the answer and return its sources

```python
rag_chain = RunnableLambda(ask_notes)
result = rag_chain.invoke("How does a perceptron learn from its mistakes?")
print(result["answer"])
```

- Empty input raises an error. No retrieved passages produces the standard refusal.
- For a cited answer, the validator checks that each bracketed ID exists in the retrieved set and that at least one ID is present.
- The app looks up the filename, page and passage from the retrieved documents. It displays each cited passage once.
- An empty, truncated or incorrectly cited response gets one retry. A second failure raises an error.

### 5. Test seven questions and refine the prompt

I ran five questions covered by my notes and two outside them. I saved the initial run, refined the prompt twice and compared each answer with its evidence. The [results](day11-results.md) include all three logs.

```powershell
python -m studybuddy.rag
```

### 6. Add Ask My Notes to Streamlit

In [app.py](../../app.py), I added a mode selector under **Conversation** and stored the notes conversation separately.

```python
mode = st.radio("Chat mode", ["AI Tutor", "Ask My Notes"], key="chat_mode")
st.session_state.setdefault("notes_chat", [])
```

After a successful question, I saved the result and displayed the supporting text on demand.

```python
result = rag_chain.invoke(question.strip())
st.session_state.notes_chat.append((question, result))
```

```python
if result["sources"]:
    with st.expander("View cited sources"):
        for item in result["sources"]:
            st.text(f"[{item['id']}] {item['label']}")
            st.text(item["passage"])
```

I launched the app and switched between modes. Each retained its own conversation during the session. Ask My Notes displays previous answers but retrieves evidence using only the current question. I need to ask each question in full.

```powershell
python -m streamlit run app.py
```

## Challenges and revision notes

| Issue I observed | What I changed or learned |
|---|---|
| Halley’s answer invented a motive for estimating military strength. | I asked the model to avoid inferring intentions or connections. The final answer stayed with the documented uses of the table. |
| A revised answer suggested a perceptron update guaranteed future success. | I added a rule to preserve conditions and avoid unsupported guarantees. The final answer described only the correction. |
| Some citations appeared together or had extra heading text. | I refined the formatting instructions and checked the citations against the actual passages. |
| The final clustering answer added a preprocessing step absent from its citation. | This remains a grounding limitation. A valid source ID cannot prove every sentence follows from the passage. |

**Remember:** Uploads in Summarise My Notes are separate from the saved Chroma index. A new upload does not automatically become searchable in Ask My Notes.
