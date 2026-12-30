# Day 10 — Retrieval experiments and results

[Learning notes](day10.md) · [Experiment code](../../studybuddy/day10_experiments.py) · [Knowledge base](../../studybuddy/kb.py)

**Challenge target met.** With similarity search at `k=3`, I found a relevant passage for **5 of 5 questions**. The target was at least 4 of 5. I reviewed the retrieved text manually. This measures retrieval on five questions, not the factual accuracy of generated answers.

## 1. Create the persistent collection

| Check | First run |
|---|---|
| Collection and storage | `studybuddy` in `./chroma_db` |
| Input | 13 documents, 40 chunks |
| Stored records | 40 |
| Sample record | `ml_introduction.pdf`, page 1, start index 0 |
| Embedding length | 384 values |
| Index setup | 17.26 seconds |

![First run creating and checking 40 Chroma records](result_images/vector-store-creation.png)

## 2. Reopen the database

| Check | First run | Second run |
|---|---|---|
| Collection at startup | Empty | Already populated |
| Document indexing | Performed | Skipped |
| Records after setup | 40 | 40 |
| Setup time | 17.26 s | 12.96 s |

The sample record ID matched across runs. Setup took **4.30 seconds less**, a reduction of (17.26 − 12.96) ÷ 17.26 × 100 = **24.91%** in this comparison. Setup time includes loading the model and opening the store.

![Second run reusing stored embeddings and retaining 40 records](result_images/vector-store-persistence.png)

<details>
<summary>Database files and Git ignore check</summary>

![Local Chroma files and the matching Git ignore rule](result_images/chroma-db-structure.png)

</details>

## 3. Ask five questions with similarity search

[Full output with all 15 passages](semantic-search-output.txt)

I recorded the first rank that provided evidence for the expected topic. Ranks start at 1. Text files have no page numbers.

| ID | Question | Right passage? | First relevant source | Evidence |
|---|---|---|---|---|
| Q1 | How does a computer learn from labelled examples? | Yes, rank 1 | `ml_notes.txt` | Supervised learning uses labelled data. |
| Q2 | Why does a model perform well on training data but poorly on unseen data? | Yes, rank 2 | `ml_notes.txt` | Names overfitting and suggests remedies. The cause needs more explanation. |
| Q3 | How can we discover hidden groups in unlabelled data? | Yes, rank 2 | `ml_notes.txt` | Identifies clustering under unsupervised learning. |
| Q4 | How did Edmund Halley use historical population data to make predictions? | Yes, rank 1, partial | `ml_introduction.pdf`, page 1 | Explains how he built the table. The prediction itself appears in experiment 4. |
| Q5 | How does a perceptron learn from its mistakes? | Yes, rank 1 | `ml_introduction.pdf`, page 4 | Describes how an incorrect prediction triggers a weight adjustment. |

### Relevance and timing

- **Hit Rate@1** was 3 ÷ 5 = **60%**. Q2 and Q3 required the second passage.
- **Hit Rate@3** was 5 ÷ 5 = **100%**. Each question had at least one relevant passage.
- Average retrieval time was **41.7 ms**. The timer covered `retriever.invoke(question)` after setup.

| Q1 | Q2 | Q3 | Q4 | Q5 |
|---:|---:|---:|---:|---:|
| 132.5 ms | 23.9 ms | 18.0 ms | 18.7 ms | 15.4 ms |

### Example for the challenge submission

**How does a perceptron learn from its mistakes?**

> Whenever it misclassified an image, it would adjust the coefficients of its linear function via a local correction.

*Patterns, Predictions, and Actions — Introduction*, Moritz Hardt and Benjamin Recht, page 4, rank 1.

Semantic search connected “learn from its mistakes” with “misclassified an image” and “adjust the coefficients” without requiring an exact phrase match.

![Perceptron question and first result from PDF page 4](result_images/semantic-search-perceptron.png)

<details>
<summary>Clustering example and retrieval timings</summary>

![The second result connects hidden groups with clustering](result_images/semantic-search-unsupervised.png)

![Retrieval times for the five baseline questions](result_images/retrieval-performance.png)

</details>

## 4. Compare two and six results per question

[Full k comparison](k-comparison-output.txt)

| Metric across five questions | k = 2 | k = 6 |
|---|---:|---:|
| Passages returned | 10 | 30 |
| Characters returned | 8,838 | 25,754 |
| Mean characters per question | 1,767.6 | 5,150.8 |
| Questions with a hit | 5/5 | 5/5 |
| Mean search time | 32.3 ms | 18.6 ms |

Six results returned **16,916 additional characters**, or **2.91 times** the text. Counts include repeated material. The first query at `k=2` took 107.4 ms. These timings alone cannot establish which setting is faster.

![Comparison of k values, retrieved text and search times](result_images/k-comparison.png)

**Why the sixth result mattered for Q4.** The first two results discussed Halley’s table. Rank 6 from PDF page 2 explained how he estimated the probability that someone of a given age would die within a year and used that estimate to price life annuities. The hit rate stayed the same, but the evidence became more complete.

![Sixth passage explaining Halley’s prediction on page 2](result_images/k6-halley-prediction.png)

## 5. Compare similarity search and MMR

[Full similarity and MMR comparison](similarity-vs-mmr-output.txt)

Both methods returned four passages per question. Maximal Marginal Relevance (MMR) considered up to 20 candidates with `lambda_mult=0.5`.

| Metric | Similarity | MMR |
|---|---:|---:|
| Total passages | 20 | 20 |
| Total characters | 17,284 | 16,011 |
| Mean search time | 42.1 ms | 42.6 ms |
| Mean pairwise cosine similarity | 0.5208 | 0.2830 |
| Hit Rate@4 | 5/5 (100%) | 4/5 (80%) |

### What changed for each question?

The decimal scores below measure similarity **between the returned passages**. Smaller values suggest more variety. They do not measure relevance to the question.

| Question | Similarity | MMR | First relevant rank, similarity / MMR |
|---|---:|---:|---|
| Q1 · Supervised learning | 0.5006 | 0.3206 | 1 / 1 |
| Q2 · Overfitting | 0.4418 | 0.2627 | 2 / 2 |
| Q3 · Clustering | 0.5218 | 0.2799 | 2 / Miss |
| Q4 · Halley | 0.5209 | 0.2313 | 1 / 1, partial in both |
| Q5 · Perceptron | 0.6190 | 0.3206 | 1 / 1 |

**Q3 explains the trade-off.** Similarity search placed the notes about clustering second. MMR returned passages on generalisation, references, causal inference and population history. None explained how to find groups in unlabelled data.

For four passages there are 4 × 3 ÷ 2 = **6 unique pairs**. I averaged their cosine similarities per question and then across the five questions. The experiment re-embedded the passages for this calculation outside the search timer.

- Mean pairwise similarity fell by (0.5208 − 0.2830) ÷ 0.5208 × 100 = **45.66%**.
- Text volume fell by 1,273 characters, or **7.37%**.
- Hit rate fell by **20 percentage points**, corresponding to one missed question.

![Final similarity search and MMR comparison](result_images/similarity-vs-mmr.png)

## Decision for Day 11

I kept **similarity search with k = 4** as a starting point. It retained a relevant passage for every question here while returning less text than six results. Two results also achieved five hits, so this test does not prove that four is optimal. For multi-part questions I will check whether the retrieved passages support each part of the answer.

## Reproduce the experiments

Run from the project root in PowerShell with `.venv312` active. These commands call each function directly. The first two commands intentionally run the same function in separate Python processes. An existing collection will be reused both times.

```powershell
python -c "from studybuddy.day10_experiments import experiment_vector_store as run; run()"
python -c "from studybuddy.day10_experiments import experiment_vector_store as run; run()"
python -c "from studybuddy.day10_experiments import experiment_semantic_search as run; run()"
python -c "from studybuddy.day10_experiments import experiment_k_comparison as run; run()"
python -c "from studybuddy.day10_experiments import experiment_similarity_vs_mmr as run; run()"
```
