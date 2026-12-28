# Day 08 — Practical experiments and results

**StudyBuddy · Document loading and summarisation · 28 December 2026**

[Learning notes and workflow diagrams](day08.md) · [Diagnostic report](result_images/day08-diagnostics.txt)

I tested three document loaders, compared two summarisation methods and added the results to the StudyBuddy web app. The measurements below come from the terminal runs. The app downloads are linked separately.

---

## Experiment 1 — Load a PDF

### Objective

Check whether the loader extracts a separate document for each page and preserves the source and page number.

### Output

| Field | Recorded value |
|---|---|
| Source | [Patterns, Predictions, and Actions — Introduction](../../data/ml_introduction.pdf) |
| Authors | Moritz Hardt and Benjamin Recht |
| Loader | `PyPDFLoader` |
| Pages / documents | 12 / 12 |
| Extracted characters | 27,009 |
| First page metadata | `page=0`, `page_label="1"`, `total_pages=12` |

![PDF preview and first-page metadata](result_images/pdf-loader.png)

### Observation

The preview began with the historical example from Breslau. Each page retained its own metadata, so I could locate a passage in the original chapter.

---

## Experiment 2 — Load and filter a webpage

### Objective

Measure how much navigation text I could remove from [Google’s What is Machine Learning?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) using an article filter.

### Output

| Measurement | Before | After |
|---|---:|---:|
| Documents | 1 | 1 |
| Characters | 16,060 | 10,925 |
| Language menu visible in preview | Yes | No |
| Metadata | URL, title, language | URL |

**Before filtering**

![Webpage preview with navigation and language options](result_images/web-loader-before-cleaning.png)

**After filtering**

![Filtered preview showing the ML article](result_images/web-loader-after-cleaning.png)

### Observation

The filter removed 5,135 characters, or 31.97% of the original text. Some interface labels remained. The source URL was preserved, but the title and language fields disappeared.

---

## Experiment 3 — Load a text file

### Objective

Verify that `TextLoader` could read my UTF-8 revision notes and retain their source.

### Output

[ml_notes.txt](../../data/ml_notes.txt) produced **one document with 1,859 characters**. Its source was `data/ml_notes.txt`.

![Text loader showing the revision notes and source](result_images/text-loader.png)

### Observation

The preview showed the ML definition followed by the learning categories. The notes were already organised by heading, so I could pass the text directly to the model.

---

## Experiment 4 — Load all local documents

### Objective

Check whether `load_all("data")` collected both local sources once.

### Output

| Local source | Documents |
|---|---:|
| PDF pages | 12 |
| Revision notes | 1 |
| **Total** | **13** |

![Combined loader showing 13 local documents](result_images/load-all.png)

### Observation

Two local files produced 13 documents because the PDF was loaded page by page. The webpage was fetched separately.

---

## Experiment 5 — Stuff summarisation

### Objective

Summarise the full filtered webpage in one request and check whether the five points preserve its main ideas.

### Output

[Read the full terminal output](stuff-summarisation-output.txt)

| Revision point | What the summary covered |
|---|---|
| Machine learning | Learning from data to predict or generate content |
| Supervised learning | Regression and classification using labelled examples |
| Unsupervised learning | Discovering groups in unlabelled data |
| Reinforcement learning | Learning a policy through rewards and penalties |
| Generative AI | Creating new content from learned patterns |

### Observation

One request produced five points in **1.03 seconds**. The summary covered the main learning categories and excluded the navigation and feedback labels visible in the input.

---

## Experiment 6 — Map-Reduce summarisation

### Objective

Summarise all 12 PDF pages and combine their individual summaries into five revision points.

### Output

[Read the page-by-page results and final summary](map-reduce-summarisation-output.txt)

| Stage | Recorded result |
|---|---|
| Map | 12 readable pages represented in the final input |
| Combine | 11,074 characters across the page summaries |
| Reduce | Five final points totalling 1,215 characters |

The five points covered demographic records and annuities, historical risk prediction, cybernetics and neural networks, pattern recognition and benchmarks, and causal inference under changing conditions.

### Observation

I could trace the final summary back to the individual page summaries. Two final bullets discussed Halley. I would combine them and use the extra point to explain why success on training data does not guarantee success on new examples.

---

## Experiment 7 — Compare speed and completeness

### Objective

Compare both runs using execution time, character reduction and coverage of the original material.

### Output

| Measurement | Stuff | Map-Reduce |
|---|---:|---:|
| Source | Google webpage | 12-page PDF |
| Input characters | 10,925 | 27,009 |
| Final characters | 929 | 1,215 |
| Character reduction | 91.50% | 95.50% |
| Final bullets | 5 | 5 |
| Recorded invocations | 1 | 11 |
| Time excluding deliberate pauses | 1.03 s | 131.25 s |
| Deliberate pauses | 0 s | 22.00 s |
| Elapsed time | 1.03 s | 153.26 s |

### Observation

**Faster run — Stuff.** The webpage took 1.03 seconds. The PDF took 153.26 seconds including 22 seconds of intentional delays. The PDF timing covers the resumed run only. It excludes PDF loading and the work done in earlier attempts.

**More balanced coverage — the webpage summary.** It captured the main categories in distinct bullets. The PDF summary covered a wider range of topics but repeated a historical example. This is my assessment of these two outputs. The inputs differed in length and subject matter, so the results cannot establish which method is generally better.

---

## Streamlit — Summarise My Notes

### Objective

Check the two study files, the upload option and the downloadable summaries from the learner’s perspective.

### Output

| Test | Input | Result |
|---|---|---|
| Stuff | `ml_notes.txt` | [Download generated notes summary](generated_summaries/ml-notes-summary.txt) |
| Map-Reduce | `ml_introduction.pdf` | [Download generated PDF summary](generated_summaries/ml-introduction-summary.txt) |

**Method selection and PDF summary**

![Streamlit showing both methods and the Map-Reduce result](generated_summaries/ui-map-reduce-summary.png)

**File upload**

![Streamlit document upload control](result_images/ui-document-upload.png)

### Observation

The same screenshot shows both method options. The two downloaded text files preserve the separate outputs. The Stuff run in the app used my TXT notes, while Experiment 5 used the Google webpage.

[Back to Day 08 learning notes](day08.md)

---

## Troubleshooting evidence

The following records explain the interruption and recovery in Experiment 6. The diagnostic report was reconstructed from terminal outputs shared during testing.

### First attempt and token diagnostics

The first run missed a truncated page 3 response because it was non-empty. It stopped at page 6 when the response was empty. A separate diagnostic on page 6 reproduced a length cutoff. The original empty response had no recorded finish reason.

| Page 6 diagnostic | Before | After |
|---|---:|---:|
| Completion limit | 1,024 | 4,096 |
| Prompt tokens | 769 | 769 |
| Completion tokens used | 1,024 | 1,502 |
| Reasoning tokens | 888 | 1,282 |
| Other completion tokens | 136 | 220 |
| Total tokens | 1,793 | 2,271 |
| Complete bullets | 3 | 5 |
| Finish reason | `length` | `stop` |

[First attempt](map-reduce-first-attempt.txt) · [Token tests and retry log reconstructed from my terminal output](result_images/day08-diagnostics.txt)

### Recovery and final result

- I reused pages 1, 2 and 4. Page 3 needed a complete response. Page 5 needed a more careful explanation of generalisation.
- I generated nine page summaries. The first Reduce attempt reached its length limit, and the second passed validation.
- The script recorded **9 + 2 = 11 invocations**. The combined page summaries contained 11,074 characters.

[Full Map-Reduce output, page summaries and final metrics](map-reduce-summarisation-output.txt)
