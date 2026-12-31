# Day 11 · RAG evaluation and Streamlit results

[Back to Day 11 learning notes](day11.md)

**StudyBuddy v0.2** answered five questions with citations and declined two questions outside the notes in each run. All seven response types matched expectations. Manual review found an unsupported detail in the final clustering answer.

## 1. Terminal evaluation

I ran `python -m studybuddy.rag` three times with the same seven questions. I kept similarity search at `k=6` and changed the prompt between runs.

| Run and full output | Response types | What I observed |
|---|---|---|
| [Initial run](rag-evaluation-output.txt) | 7/7 | Q1 made generalisation sound automatic. Q4 added an unsupported claim about advising the king. |
| [First refinement](rag-evaluation-after-refinement.txt) | 7/7 | The Halley answer improved. Q1 repeated citations, Q3 added a heading and Q5 overstated the effect of one correction. |
| [Final run](rag-final-evaluation.txt) | 7/7 | Q1 qualified generalisation, Q4 stayed with the evidence and Q5 removed the guarantee. Q3 still went beyond the passage. |

### Manual review of the final run

| Question | Evidence | Review |
|---|---|---|
| How does a computer learn from labelled examples? | ml_notes.txt and ml_introduction.pdf, p. 5 | Described supervised learning and possible generalisation to examples from the same distribution. |
| What is overfitting and how can it be reduced? | ml_notes.txt | The definition and all three suggested remedies appear in the notes. |
| How can we discover hidden groups in unlabelled data? | ml_notes.txt | The notes list clustering and dimensionality reduction. They do not describe using dimensionality reduction before clustering. |
| How did Edmund Halley use historical population data to make predictions? | ml_introduction.pdf, pp. 1–2 | The passages support the life table, population estimates, mortality odds and annuity pricing. |
| How does a perceptron learn from its mistakes? | ml_introduction.pdf, p. 4 | The passage describes adjusting coefficients after a misclassification. |
| What is the capital of Australia? | No supporting passage | Correct refusal. |
| Explain the architecture of GPT-4 in detail. | No supporting passage | Correct refusal. |

The automated score measures whether the model answered or declined as expected. Manual review checks whether the cited passage supports each claim. Neither test independently verifies the accuracy of the original textbook or notes.

## 2. Streamlit experiments

### PDF answer with a page reference

The perceptron answer cites page 4. Expanding the source reveals the sentence about correcting coefficients after a mistake.

![Perceptron answer and PDF page 4](result_images/rag-answer-with-source.png)

### Multiple passages from one PDF

The Halley answer cites three excerpts. The terminal log maps `[1]` and `[5]` to page 1 and `[6]` to page 2. The screenshot shows the beginning of the expanded evidence.

![Halley answer with three inline citations](result_images/rag-multiple-sources.png)

### Plain text source

The answer cites ml_notes.txt for regularisation, simpler models and more representative training data. The filename is enough because the text file has no pages.

![Overfitting explanation with revision notes](result_images/rag-text-source.png)

### Same question in both modes

**What is the capital of Australia?**

Ask My Notes replied “I don't know from these notes.” No source expander appeared.

![Ask My Notes declining an unsupported question](result_images/rag-unknown-question.png)

AI Tutor answered Canberra using general knowledge.

![AI Tutor answering the same question](result_images/ai-tutor-comparison.png)

### Mode switching

I switched between both modes without clearing the chat. Each mode retained its own answers in the same session. This was a manual check of displayed history. The notes retriever still processes each question independently.
