# Day 10 — Vector stores and retrievers

**StudyBuddy · 30 December 2026 · 14 Days of AI Agents**

[Results and screenshots](day10-results.md) · [Knowledge base code](../../studybuddy/kb.py) · [Experiment code](../../studybuddy/day10_experiments.py)

I built a searchable collection of **40 passages** from my machine learning notes and textbook. StudyBuddy can now reopen the collection, find relevant text and show its source. Day 11 will use those passages to generate answers.

## 1. Understand the two jobs

| Job | What happens | When it runs |
|---|---|---|
| Indexing | Split documents into passages, turn each passage into a vector and save the records. | Once for an empty collection |
| Retrieval | Turn a question into a vector and find passages with similar meanings. | For each question |

A **vector** is a list of numbers. An **embedding** is a vector a model generates to represent text. I used the same MiniLM model for the passages and questions so I could compare them.

For example, I asked how to find “hidden groups” in unlabelled data. StudyBuddy returned a passage that mentioned “clustering”. This is **semantic search**. It can match a concept even when the wording differs.

## 2. Prepare the local environment

I ran StudyBuddy from the project root in PowerShell using Python 3.12.0 and the new `.venv312` environment. I added two tested versions to [requirements.txt](../../requirements.txt).

```text
langchain-chroma==1.2.0
chromadb==1.5.9
```

- **ChromaDB** stores the records and searches them locally.
- **LangChain Chroma** connects that database to my Python code.
- **Persistence** means saving data to disk so it remains available after Python exits.

I installed the project dependencies and checked that Day 09 still produced 40 vectors with 384 values each. The [troubleshooting section](#8-challenges-and-solutions) explains why I switched Python versions.

## 3. Build the index in `studybuddy/kb.py`

I reused three functions from earlier days.

| Function | Role |
|---|---|
| `load_all("data")` | Load 12 PDF pages and one text file as 13 LangChain documents. |
| `split_docs(docs)` | Create 40 chunks with a maximum of 1,000 characters and a target overlap of 200. Keep the original metadata. |
| `get_embeddings()` | Load `sentence-transformers/all-MiniLM-L6-v2` on the CPU and normalise the vectors. |

I added `build_index()` to open the collection and populate it only when empty. This is the core logic, with logging omitted.

```python
def build_index():
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db"
    )

    if not store.get(limit=1, include=[])["ids"]:
        chunks = split_docs(load_all("data"))
        if not chunks:
            raise ValueError("No readable chunks found.")
        store.add_documents(chunks)

    return store
```

A **collection** is a named group of records. The check asks for at most one record ID. An empty list means the collection has no records. When I call `add_documents()`, Chroma uses the configured embedding function and saves the text, vector and metadata together.

```mermaid
flowchart TD
    A["Open the studybuddy collection"] --> B{"Any record IDs?"}
    B -->|No| C["Load 13 documents and split into 40 chunks"]
    C --> D["Generate embeddings and save records"]
    B -->|Yes| E["Reuse the saved records"]
    D --> F["Return the vector store"]
    E --> F
```

Each record includes a unique ID, the original chunk text, a 384-value embedding and source information. The **start index** is the character position within the original document or PDF page. PDF page indices start at zero, so I add one for display. A plain text file has no page number.

## 4. Check that persistence works

I ran the same experiment in two separate Python processes.

1. **First run:** the empty collection received 40 records. Setup took 17.26 seconds.
2. **Second run:** the program skipped indexing. The count stayed at 40 and the sample record ID matched. Setup took 12.96 seconds.

The second run took 4.30 seconds less. It still loaded the model because the Python process was new. The model is needed to embed future questions.

I checked the database directory with `tree chroma_db /F`. It contained `chroma.sqlite3` and binary index files. I verified that Git ignores `chroma_db/` so the generated database stays local.

**Limitation:** the empty-collection check prevents repeat indexing on these runs. It cannot detect changed files, deleted passages or a partially built index. If the source material changes, I need to update or rebuild the index deliberately.

## 5. Retrieve passages with `get_retriever()`

A **retriever** takes a question and returns matching documents. The number of passages requested is called **k**. I added `get_retriever()` to `kb.py` and tested it in `day10_experiments.py`.

```python
from studybuddy.kb import build_index, get_retriever

store = build_index()
retriever = get_retriever(k=3, search_type="similarity", store=store)
results = retriever.invoke("How does a perceptron learn from its mistakes?")

for rank, doc in enumerate(results, start=1):
    page = doc.metadata.get("page")
    print(rank, doc.metadata.get("source"), page + 1 if page is not None else "N/A")
    print(doc.page_content)
```

```mermaid
flowchart TD
    A["Question"] --> B["Generate a 384-value query vector"]
    B --> C["Find similar stored vectors"]
    C --> D{"Retrieval method"}
    D -->|Similarity| E["Select the closest passages"]
    D -->|MMR| F["Balance relevance and variety"]
    E --> G["Return up to k passages with source metadata"]
    F --> G
    G --> H["Read the passages and check the evidence"]
```

For the perceptron question, the first result on PDF page 4 described how the model adjusts its coefficients after a mistake. That is the kind of direct evidence I want to pass to an LLM.

## 6. Evaluate retrieval with five questions

I used the same questions for each comparison. A **hit** means at least one of the returned passages was relevant to the question. I separately checked whether it explained the whole answer.

**Hit Rate@k = questions with a relevant passage in the first k results ÷ total questions × 100.**

| Experiment | What I changed | What I learned |
|---|---|---|
| Semantic search | Start with `k=3`. | Three questions had a relevant first result. All five had a relevant passage in the top three. |
| Number of results | Compare `k=2` and `k=6`. | Both found a relevant passage for all five questions. The sixth result for Halley explained the prediction that the first two only hinted at. |
| Retrieval method | Keep `k=4` and compare similarity search with MMR. | Similarity found a relevant passage for 5/5 questions. MMR found one for 4/5 and missed the clustering passage. |

### How MMR works

**Maximal Marginal Relevance (MMR)** tries to avoid selecting passages that repeat what has already been retrieved. It starts with a relevant passage, then considers both relevance to the question and similarity to previously selected passages.

- `fetch_k=20` gives MMR up to 20 candidates to choose from.
- `k=4` requests four final passages.
- `lambda_mult=0.5` gives the relevance and repetition terms equal weight. A larger value favours relevance.

I compared the four returned passages with each other. Four passages form six unique pairs. I averaged their cosine similarities for each question, then averaged across the five questions. A lower score suggests greater variety. It cannot tell me whether the passages answer the question.

## 7. Choose a starting point for Day 11

I kept **similarity search with `k=4`** as the default. It found relevant evidence for all five questions and returned less text than `k=6`. For questions that need more detail, I will check whether the first results cover the entire question before deciding to retrieve more.

The most useful lesson came from the Halley question. Finding a passage about a life table is different from finding one that explains how Halley used it to predict mortality. [See the five questions, scores and evidence](day10-results.md).

## 8. Challenges and solutions

### Python 3.15 could not install the selected ChromaDB version

1. The first dry run tried older package versions. This is called **backtracking**. It eventually tried building NumPy 1.26.4 from source and stopped because it could not find a compiler.
2. I restricted pip to prebuilt packages and specified the exact Chroma versions. This exposed the blocker for those versions. Pip could not find a compatible `onnxruntime>=1.14.1` distribution for my Python 3.15 setup.
3. I kept the original `.venv` and created `.venv312` with Python 3.12. The same compatibility check found ONNX Runtime 1.32.0.
4. I installed the project dependencies. `pip check` reported no broken requirements, the Chroma imports worked and the Day 09 count and dimension checks passed again.

<details>
<summary>PowerShell commands used during migration</summary>

Run the creation step only when setting up a new environment. For an existing one, start with activation.

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --dry-run --only-binary=:all: "langchain-chroma==1.2.0" "chromadb==1.5.9"
python -m pip install -r requirements.txt
python -m pip check
python -m studybuddy.kb
git check-ignore -v .env .venv/ .venv312/ chroma_db/ .day08-cache/ untouched/
```

</details>

### Other observations

| Issue | How I handled it |
|---|---|
| The Hugging Face download warning appeared again. | The public model loaded successfully. No token was required for this run. |
| Some apostrophes and dashes appeared incorrectly in the first saved transcript. | I configured Python and PowerShell for UTF-8. The later comparison output displayed the punctuation correctly. |
| The first search sometimes took much longer. | I kept the recorded times and treated them as single-run observations. Repeated, warmed-up runs would give a fairer speed comparison. |
| More varied passages sometimes missed the answer. | I checked results manually against the question before choosing a retrieval strategy. |
