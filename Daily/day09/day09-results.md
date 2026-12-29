# Day 09 — Experiment results

[Learning notes](day09.md) · [Experiment code](../../studybuddy/day09_experiments.py) · [Knowledge base](../../studybuddy/kb.py)

**Result:** 13 documents → 40 chunks → 40 embeddings, each with 384 dimensions. All selected chunks fit the 256-token input limit.

## 1. Text splitting

[Full text splitting output](text-splitting-output.txt)

| Source | Documents | Characters |
|---|---:|---:|
| ML introduction PDF | 12 | 27,009 |
| ML revision notes | 1 | 1,859 |
| **Total** | **13** | **28,868** |

The first two chunks came from page 1 and contained 964 and 998 characters. Both included the passage about Neumann’s data. The second ended mid-sentence with “between age one and”.

![Repeated passage at the boundary between chunks 1 and 2](result_images/chunk-overlap.png)

## 2. Chunk size comparison

[Full chunk comparison](chunk-size-comparison.txt)

| Size in characters | Target overlap | Chunks | Min length | Max length | Mean length |
|---:|---:|---:|---:|---:|---:|
| 300 | 200 | 252 | 158 | 299 | 261.49 |
| **1,000** | **200** | **40** | **213** | **998** | **827.40** |
| 2,000 | 200 | 22 | 294 | 1,999 | 1,377.50 |

I checked the first three endings for each setting. Two of three ended mid-sentence at 300, two of three at 1,000 and all three at 2,000. These observations cover nine samples only. PDF page numbers also appeared in some endings.

![Terminal comparison of chunk counts and lengths](result_images/chunk-size-comparison.png)

## 3. First local embedding

I embedded S1 from the sentence list below using `sentence-transformers/all-MiniLM-L6-v2` on the CPU.

| Shape | Minimum | Maximum | Mean | Norm |
|---|---:|---:|---:|---:|
| `(384,)` | −0.113476 | 0.154875 | −0.000341 | 1.000000 |

![First ten embedding values and vector statistics](result_images/embedding-generation.png)

## 4. Cosine similarity

[Full sentence and score output](cosine-similarity-output.txt)

| ID | Sentence |
|---|---|
| S1 | Supervised learning uses labelled data to train machine learning models. |
| S2 | A model learns from input examples paired with correct answers. |
| S3 | Overfitting occurs when a model performs well on training data but poorly on unseen data. |
| S4 | A chef prepares delicious pasta using fresh tomatoes. |
| S5 | The cricket team won the final match by six wickets. |
| S6 | Regular exercise improves cardiovascular health. |

![Cosine similarity heatmap for all six sentences](result_images/cosine-similarity-heatmap.png)

| Rank | Pair | Cosine similarity |
|---:|---|---:|
| 1 | S1 and S2 | 0.4277 |
| 2 | S1 and S3 | 0.2922 |
| 3 | S2 and S3 | 0.2669 |
| 4 | S2 and S4 | 0.1342 |
| 5 | S1 and S5 | 0.0821 |
| 6 | S2 and S5 | 0.0596 |
| 7 | S3 and S4 | 0.0474 |
| 8 | S1 and S4 | 0.0453 |
| 9 | S3 and S5 | 0.0435 |
| 10 | S5 and S6 | 0.0326 |
| 11 | S4 and S6 | 0.0178 |
| 12 | S3 and S6 | -0.0024 |
| 13 | S4 and S5 | -0.0092 |
| 14 | S2 and S6 | -0.0194 |
| 15 | S1 and S6 | -0.0297 |

**Strongest match.** S1 and S2 both describe supervised learning using different words. They scored 0.4277. All three ML pairs occupied the first three places.

**Surprising pair.** I expected cricket and exercise to score higher than learning and cooking. Instead, S2 and S4 scored 0.1342, compared with 0.0326 for S5 and S6. The scores show the ranking, but cannot explain its cause.

![Terminal ranking of all 15 unique comparisons](result_images/cosine-similarity.png)

## 5. Embedding input limit

[Full token audit](embedding-token-limit.txt)

I included special tokens and disabled truncation while counting. The limit was 256 tokens.

| Characters | Chunks | Min tokens | Max tokens | Mean tokens | Over limit | Share over limit |
|---:|---:|---:|---:|---:|---:|---:|
| 300 | 252 | 33 | 87 | 52.60 | 0 | 0.00% |
| **1,000** | **40** | **49** | **242** | **161.62** | **0** | **0.00%** |
| 2,000 | 22 | 79 | 421 | 267.86 | 12 | 54.55% |

**Decision.** I chose 1,000 characters with 200 overlap. This produced 212 fewer chunks than the 300-character setting, and all 40 fit the model. The 54.55% figure measures the share of oversized chunks at 2,000 characters. It does not measure the amount of text lost.

![Token counts and oversized chunks for each setting](result_images/embedding-token-limit.png)

## 6. Knowledge base verification

```powershell
python -m studybuddy.kb
```

| Check | Observed result |
|---|---|
| Documents loaded | 13 |
| Chunks generated | 40 |
| First chunk | PDF page 1, start index 0, 964 characters |
| Embedding count | 40 of 40 passed |
| Dimensions | All 40 vectors had 384 values |
| Matrix shape | (40, 384) |

![Successful verification of the knowledge base module](result_images/knowledge-base-verification.png)

## Reproduce the five experiments

Run these commands individually from the repository root with the virtual environment active. Each calls one function directly, so there is no need to edit the module’s main block between runs.

```powershell
python -c "from studybuddy.day09_experiments import experiment_text_splitting as run; run()"
python -c "from studybuddy.day09_experiments import experiment_chunk_sizes as run; run()"
python -c "from studybuddy.day09_experiments import experiment_embeddings as run; run()"
python -c "from studybuddy.day09_experiments import experiment_cosine_similarity as run; run()"
python -c "from studybuddy.day09_experiments import experiment_token_limits as run; run()"
```
