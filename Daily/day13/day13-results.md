# Day 13 results · StudyBuddy v0.3

[Build notes](day13.md) · [Workflow JSON](../../n8n/day13-studybuddy-agent.json)

**All four tool-selection tests passed.** The factual answer needed one correction. StudyBuddy chose the appropriate tool for each question, including when to skip both tools.

## Execution summary

| Test | Time | Tokens | Model calls | Memory calls | Wikipedia calls | Calculator calls |
|---|---:|---:|---:|---:|---:|---:|
| 1. Introduction | 1.718 s | 544 | 1 | 2 | 0 | 0 |
| 2. Factual lookup | 8.121 s | 5,110 | 4 | 4 | 3 | 0 |
| 3. Arithmetic | 1.983 s | 5,006 | 2 | 2 | 0 | 1 |
| 4. Recall | 1.531 s | 2,522 | 1 | 2 | 0 | 0 |
| **Total** | **13.353 s** | **13,182** | **8** | **10** | **3** | **1** |

These figures come from four turns in one chat. Times are per workflow run. The total includes the failed Wikipedia call. The factual lookup took the longest and involved the most model calls.

## 1. Introduce a study topic

> Hi! Today I am studying attention mechanisms.

StudyBuddy asked which aspect I wanted to explore. Neither tool ran. This established the topic for the final memory test.

[Execution](result_images/experiment-1-execution.png) · [Reply and logs](result_images/experiment-1-output.png)

## 2. Look up the Transformer paper

> Who introduced the Transformer paper and when?

The agent tried three queries without another message from me.

| Attempt | Query | Time | Result |
|---|---|---:|---|
| [1](result_images/wikipedia-first-attempt-error.png) | Transformer paper authors and publication date | 706 ms | The tool reported `Cannot read properties of undefined (reading 'search')`. |
| [2](result_images/wikipedia-second-attempt-irrelevant.png) | Attention is All You Need paper authors and publication date | 2.665 s | The first visible result concerned ADHD. |
| [3](result_images/wikipedia-third-attempt-success.png) | Attention is All You Need | 2.154 s | The matching article identified the Transformer paper and its year. |

**Answer check.** The agent correctly identified Ashish Vaswani and seven co-authors, the paper *Attention Is All You Need* and the year 2017. It called the event the 30th conference. The [original paper, page 1](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) says **31st conference**. The [proceedings](https://papers.nips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html) list **volume 30**.

**Lesson.** I checked three things separately. Did the tool run? Did it find the right article? Did the reply accurately describe the source?

[Workflow execution](result_images/experiment-2-execution.png)

## 3. Calculate the size of an attention matrix

> If an attention matrix is 512 by 512, how many cells is that?

The Calculator input was `512*512` and the output was `262144`. The reply matched the tool result. The logs show one model call before Calculator and one afterwards. Wikipedia stayed idle.

![Calculator input, result and final answer](result_images/calculator-tool-output.png)

[Execution](result_images/experiment-3-execution.png) · [Model output](result_images/experiment-3-output.png)

## 4. Recall the original topic

> What topic did I say I am studying today?

StudyBuddy recalled **attention mechanisms** and linked the topic to our later question about matrices. Simple Memory ran twice. Neither external tool ran. This confirms recall within the same chat.

![StudyBuddy recalling the topic with memory and model logs](result_images/experiment-4-memory-output.png)
