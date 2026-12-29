# Day 09 — Text splitting and embeddings

**StudyBuddy · 29 December 2026 · 14 Days of AI Agents**

[Experiment results and screenshots](day09-results.md) · [Experiment code](../../studybuddy/day09_experiments.py) · [Knowledge base module](../../studybuddy/kb.py)

I chose **1,000 characters per chunk with a target overlap of 200**. All 40 chunks fit the embedding model’s input limit. At 2,000 characters, 12 of 22 chunks were too long. At 300 characters, the same documents produced 252 chunks.

## 1. What I built

On Day 08 I loaded and summarised documents. Today I prepared those documents for semantic search. A student might ask about “examples paired with correct answers” even when the notes use the phrase “labelled data”. Embeddings give us a way to compare these different descriptions.

```mermaid
flowchart TD
    A["12 PDF pages"] --> C["load_all • 13 documents"]
    B["1 text file"] --> C
    C --> D["split_docs • 1,000 characters with 200 overlap"]
    D --> E["40 chunks with source metadata"]
    F["get_embeddings • local MiniLM model"] --> G["embed_documents"]
    E --> G
    G --> H["40 vectors with 384 values each"]
    H --> I["Check vector count and dimensions"]
    I -.-> J["Day 10 • Store and retrieve vectors"]
```

Day 09 generated the vectors in memory. I will test whether search returns the right passages when I add retrieval.

## 2. Set up the environment

I used the existing Windows virtual environment with Python 3.15.2. I checked installation compatibility with `--dry-run`, installed the packages and added these four dependencies to [requirements.txt](../../requirements.txt).

| Package | Purpose |
|---|---|
| `langchain-text-splitters` | Split LangChain documents while retaining metadata |
| `langchain-huggingface` | Use a local embedding model through LangChain |
| `sentence-transformers` | Inspect the model’s tokenizer and input limit |
| `numpy` | Calculate vector lengths, dot products and summary statistics |

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

The dependency check and import test passed. The first model run downloaded the weights and tokenizer. I used the CPU for local inference.

## 3. Split the documents and inspect boundaries

In [loaders.py](../../studybuddy/loaders.py), `load_all("data")` loaded 12 pages from `ml_introduction.pdf` and one document from `ml_notes.txt`. Together they contained 28,868 characters.

In [day09_experiments.py](../../studybuddy/day09_experiments.py), I started with two chunks from page 1. They contained 964 and 998 characters. The end of the first chunk repeated at the start of the second, which helped preserve context.

- **Chunk size** sets a maximum length measured here in characters. A chunk can end earlier at a suitable boundary.
- **Overlap** repeats part of the preceding chunk. The actual overlap can be smaller than the target.
- **Recursive splitting** tries paragraph breaks, line breaks, spaces and finally individual characters. It can split a sentence midway.
- **Metadata** identifies the source and original page. Each PDF page is a separate document, so the splitter cannot carry overlap across pages in this setup.

I held the overlap at 200 and compared 300, 1,000 and 2,000 characters. At 300, the target overlap was two thirds of the chunk size. This helps explain why that run produced so many chunks. I inspected the first three chunks per setting and found incomplete sentences at every size.

## 4. Generate a local embedding

I used `sentence-transformers/all-MiniLM-L6-v2`. The tokenizer breaks input into units the model understands. The model represents a whole passage with a vector of 384 numbers.

```python
from studybuddy.kb import get_embeddings

embeddings = get_embeddings()
vector = embeddings.embed_query(
    "Supervised learning uses labelled data to train machine learning models."
)
```

One sentence produced a vector with shape `(384,)`. Normalisation scales the vector to length 1 while preserving its direction. For example, dividing `[3, 4]` by its length of 5 gives `[0.6, 0.8]`.

**Three different measurements** matter here. The splitter counts characters, the model limits input tokens, and 384 describes the number of output values.

## 5. Compare six sentences

I embedded three ML sentences and three about cooking, cricket and health. I compared each pair once with `combinations(sentences.keys(), 2)`. Six sentences give 6 × 5 ÷ 2 = **15 unique pairs**.

```python
import numpy as np

def cosine_similarity(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
```

For non-zero vectors, cosine similarity measures how closely their directions align. For unit vectors the dot product alone gives the same result. A score near zero means little alignment. A score of 0.4277 is a similarity score, not a percentage of accuracy.

```mermaid
flowchart TD
    A["Three ML sentences"] --> C["Embed six sentences"]
    B["Three other topics"] --> C
    C --> D["Select 15 unique pairs"]
    D --> E["Calculate cosine similarity"]
    E --> F["Rank scores and inspect unexpected matches"]
```

All three ML pairs ranked above the other 12. The strongest match was **S1 and S2 at 0.4277**. The [full ranking and heatmap](day09-results.md#4-cosine-similarity) show the surprising result for S2 and S4.

## 6. Check the model’s input limit

I counted tokens before truncation, including special tokens, so that oversized chunks would remain visible in the test.

```python
from sentence_transformers import SentenceTransformer
from studybuddy.kb import EMBEDDING_MODEL

model = SentenceTransformer(EMBEDDING_MODEL, device="cpu")
limit = model.max_seq_length
counts = [
    len(model.tokenizer.encode(
        chunk.page_content, add_special_tokens=True, truncation=False
    ))
    for chunk in chunks
]
exceeded = sum(count > limit for count in counts)
```

Here, `chunks` is the list produced for each tested size. The model reported a limit of **256 tokens**. The largest 1,000-character chunk used 242 tokens, leaving 14 spare. I will recheck new documents because the number of tokens per character varies.

## 7. Build and verify the reusable module

In [kb.py](../../studybuddy/kb.py), I separated the two operations I will reuse on Day 10.

| Function | Implementation |
|---|---|
| `split_docs(docs)` | Uses `RecursiveCharacterTextSplitter` with `length_function=len`, size 1,000, overlap 200 and `add_start_index=True`. The index is relative to the source document or PDF page. |
| `get_embeddings()` | Returns a CPU-based `HuggingFaceEmbeddings` model with normalised output. `@lru_cache(maxsize=1)` reuses the loaded model within one Python process. |

The verification block runs when I execute the module directly.

```powershell
python -m studybuddy.kb
```

It extracts each chunk’s text, calls `embed_documents(texts)` and checks the result. All 40 chunks produced one 384-dimensional vector each. This confirmed the output shape of **(40, 384)**. The Streamlit interface stayed unchanged.

## 8. Challenges and lessons

| What I observed | What I learned or did |
|---|---|
| Some chunks ended mid-sentence or with a page number. | I checked the surrounding text manually. Punctuation alone cannot identify every incomplete sentence. |
| The 2,000-character setting exceeded MiniLM’s limit on 12 chunks. | I selected 1,000 characters after counting tokens across the current documents. |
| Hugging Face warned about unauthenticated downloads. | The public model downloaded successfully without a token. |
| Windows warned about symlink support. | Caching still worked and may use more disk space. I left Windows settings unchanged. |
| Some unrelated sentences had positive scores. | I compared rankings across the test set. A positive score alone does not establish relevance. |
