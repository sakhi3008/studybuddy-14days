# Day 12 · Workflow results

[Learning notes](day12.md) · [Exported workflow](../../n8n/day12-intro-workflow.json)

**Result** — One Wikipedia article passed through four workflow nodes. The connected Groq model returned three revision points in one JSON item.

## 1. Complete workflow

The green checks show a successful run. The solid connections carried one item between steps. The dotted connection linked the Groq Chat Model to the Basic LLM Chain.

![Successful run of all four main nodes and the connected Groq model](result_images/workflow-execution.png)

## 2. HTTP Request · Inspect the article

The GET request returned one item titled **Transformer (deep learning)**. The first view shows the title and metadata.

![Wikipedia response showing the article title and metadata](result_images/http-request-output.png)

Further down, I found the plain-text `extract` and the HTML-formatted `extract_html`. I used the plain text for the prompt.

![Article summary in the extract and extract_html fields](result_images/http-request-content.png)

## 3. Edit Fields · Verify the mapping

The output still contained one item. Only `title` and `extract` remained. This confirmed that the expressions resolved to the article content.

![Two mapped expressions and the resulting JSON item](result_images/edit-fields-output.png)

## 4. Basic LLM Chain · Review the response

The model returned a single `text` field. The `\\n` sequences in JSON represent line breaks between bullets.

![Chain prompt and three generated revision points](result_images/llm-revision-output.png)

### Generated revision points

- Transformers use multi-head attention to process tokens, amplifying important ones and reducing less relevant signals.
- Input data (text, images, audio) is split into tokens, each turned into a vector via an embedding layer.
- Because self-attention ignores order, transformers add positional encodings or causal masking to keep track of token sequence.

### Manual review

| Check | Observation |
|---|---|
| Exactly three bullets | Passed |
| Each bullet under 30 words | Passed |
| No introduction or conclusion | Passed |
| Support from the source | The first two points follow the extract. The third compresses two different ideas. |

**More precise wording for point 3** — Positional encodings help Transformers track token order. Causal masking can also provide an implicit signal about position.

The original model output is preserved above. The revised sentence is my review note.

## 5. Export check

I saved the workflow in `n8n/day12-intro-workflow.json` and ran this PowerShell check from the repository root.

```powershell
Select-String -Path ".\\n8n\\day12-intro-workflow.json" -Pattern "gsk_|Bearer |sk-ant-" -Quiet
```

The result was `False`. None of the three patterns matched. A manual review of the exported fields is still useful before sharing.
