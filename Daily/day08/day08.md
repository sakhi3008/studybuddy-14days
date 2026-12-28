# Day 08 — Load your documents and summarise them

**Challenge:** 14 Days of AI Agents — Indian Data Club × Codebasics  
**Project:** StudyBuddy — Machine Learning Study Assistant  
**Milestone:** StudyBuddy v0.1 in progress

[View experiments, screenshots and summaries](day08-results.md) · [StudyBuddy home](../../README.md)

## Learning objective

I added **Summarise My Notes** to StudyBuddy. A learner can now choose a PDF or text file, generate five revision points and download them. I also compared two ways of summarising study material using a Google webpage and a 12-page PDF.

## Part 1 — Load and inspect the study materials

### Step 1 — Prepare the environment

I added `langchain-community`, `pypdf` and `beautifulsoup4` to [requirements.txt](../../requirements.txt). From the project root in Windows PowerShell, I ran the following commands.

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

The installation check reported no broken requirements. I also imported all three loaders before starting the experiments.

| Dependency | What I used it for |
|---|---|
| `langchain-community` | Load PDF, webpage and TXT content into a common format |
| `pypdf` | Extract text from individual PDF pages |
| `beautifulsoup4` | Select the article from the webpage’s HTML |

### Step 2 — Collect one PDF, one webpage and one text file

I placed the two local files in `data/`. I kept the webpage URL in [day08_experiments.py](../../studybuddy/day08_experiments.py) so the loader could fetch it directly.

In [studybuddy/loaders.py](../../studybuddy/loaders.py), I gave each input type its own function.

| Input | Function | What came back |
|---|---|---|
| [Introduction PDF](../../data/ml_introduction.pdf) | `load_pdf()` with `PyPDFLoader` | 12 documents, one per page |
| [Google’s ML article](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) | `load_web()` with `WebBaseLoader` | One document |
| [My ML revision notes](../../data/ml_notes.txt) | `load_text()` with `TextLoader` | One UTF-8 document |
| Local PDF and TXT files | `load_all("data")` | 13 documents, excluding the external URL |

**PDF credit** — Moritz Hardt and Benjamin Recht, *Patterns, Predictions, and Actions*, [Introduction](https://mlstory.org/pdf/introduction.pdf). The [book site](https://mlstory.org/) lists [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) for its text.

### Step 3 — Write and test the three loaders

I first checked the PDF with `PdfReader`. It reported 12 pages and returned readable text from page 1. I then used the three functions below to load the materials. The code snippets throughout these notes show the essential logic from the linked files.

```python
pdf_documents = load_pdf("data/ml_introduction.pdf")
web_documents = load_web("https://developers.google.com/machine-learning/intro-to-ml/what-is-ml")
text_documents = load_text("data/ml_notes.txt")

for docs in (pdf_documents, web_documents, text_documents):
    print("Total documents", len(docs))
    if docs:
        print("First document metadata", docs[0].metadata)
        print("Preview", docs[0].page_content[:400])
        print("Characters", sum(len(doc.page_content) for doc in docs))
```

A LangChain **Document** has two fields I used here.

| Field | What it contains | How I used it |
|---|---|---|
| `page_content` | Extracted text | Preview, character count and model input |
| `metadata` | Details such as the source and page number | Trace each document back to its origin |

The PDF showed `page=0` and `page_label="1"` for the same page. Python starts counting at zero, while the printed chapter starts at one. These details will help identify sources when StudyBuddy answers questions from documents.

### Step 4 — Load the local folder with `load_all(folder)`

I added this function in [loaders.py](../../studybuddy/loaders.py) so future workflows can read the folder without hard-coding every filename.

```python
from pathlib import Path

def load_all(folder):
    documents = []
    for file in sorted(Path(folder).iterdir()):
        if not file.is_file():
            continue
        if file.suffix.lower() == ".pdf":
            documents.extend(load_pdf(str(file)))
        elif file.suffix.lower() == ".txt":
            documents.extend(load_text(str(file)))
    return documents
```

Each loader returns a list. `extend()` adds its individual documents to one combined list. This explains why two files produced **13 documents**. I kept generated summaries outside `data/` so future runs would only load the source materials.

```mermaid
flowchart TD
    A["data folder"] --> B["load_all checks file types"]
    B --> C["PDF loader"]
    B --> D["Text loader"]
    C --> E["12 page documents"]
    D --> F["1 notes document"]
    E --> G["13 local documents"]
    F --> G
    H["Google article URL"] --> I["Web loader"]
    I --> J["1 separate web document"]
    G --> K["Inspect counts, text and metadata"]
    J --> K
```

### Step 5 — Prepare the webpage for summarisation

I narrowed the parser to the article in `load_web()`.

```python
from bs4 import SoupStrainer
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader(
    web_paths=(url,),
    requests_kwargs={"timeout": 30},
    raise_for_status=True,
    bs_kwargs={"parse_only": SoupStrainer("article")},
    bs_get_text_kwargs={"separator": "\n", "strip": True}
)
```

Extraction fell from 16,060 to 10,925 characters.

## Part 2 — Generate and compare summaries

### Step 6 — Build the shared prompt and chain

In [studybuddy/chains.py](../../studybuddy/chains.py), I asked the model for five beginner-friendly bullets based only on the supplied text. I asked it to preserve technical terms, avoid repetition and ignore unrelated page controls.

```python
summarise_chain = (
    summarise_prompt
    | get_llm(temperature=0, max_tokens=4096)
    | StrOutputParser()
)
```

The prompt supplies instructions, the model writes the summary and the parser returns its text. The example shows the final configuration.

The placeholder `{text}` lets the same prompt accept an article, one PDF page or a collection of page summaries. A low temperature helps keep the wording consistent. I still checked the content against each source.

### Step 7 — Summarise the webpage with Stuff

In [day08_experiments.py](../../studybuddy/day08_experiments.py), I joined the full extracted text and timed the chain call.

```python
web_text = "\n\n".join(doc.page_content for doc in web_documents)
start = time.perf_counter()
summary = summarise_chain.invoke({"text": web_text})
elapsed = time.perf_counter() - start
```

This works when the instructions and input fit within the model’s context window. I measured how much shorter the summary was using `100 * (1 - len(summary) / len(web_text))`.

I ran the loader tests and the webpage summary together.

```powershell
python -m studybuddy.day08_experiments
```

### Step 8 — Summarise the PDF with Map-Reduce

The **context window** is the amount of text a model can handle in one interaction, measured in tokens. A long document may exceed it. With Map-Reduce, each page gets its own request and the final request receives the shorter page summaries. The combined summaries must still fit in the model’s context window.

In [day08_map_reduce.py](../../studybuddy/day08_map_reduce.py), I skipped empty pages, generated or recovered each page summary, then combined them. This example shows the two stages.

```python
# Conceptual example. The actual script adds validation, retries and checkpoints.
summaries = [
    summarise_chain.invoke({"text": page.page_content})
    for page in pages if page.page_content.strip()
]
final = summarise_chain.invoke({"text": "\n\n".join(summaries)})
```

```powershell
python -m studybuddy.day08_map_reduce
```

```mermaid
flowchart TD
    A["Filtered webpage"] --> B["Stuff — send full article once"]
    B --> C["Five revision points"]
    D["12 readable PDF pages"] --> E["Map — summarise each page"]
    E --> F["Combine page summaries"]
    F --> G["Reduce — summarise combined text"]
    G --> H["Five revision points"]
    C --> I["Compare time and source coverage"]
    H --> I
```

### Step 9 — Compare speed and completeness

| Measurement | Stuff · webpage | Map-Reduce · PDF |
|---|---:|---:|
| Input characters | 10,925 | 27,009 |
| Final characters | 929 | 1,215 |
| Character reduction | 91.50% | 95.50% |
| Processing time excluding deliberate pauses | 1.03 s | 131.25 s |
| Elapsed time for the recorded run | 1.03 s | 153.26 s |

**Which was faster?** Stuff finished first. The PDF run reused three saved page summaries and included 22 seconds of deliberate pauses. Both measurements exclude document loading. A controlled speed comparison would use the same source and fresh runs.

**Which was more complete?** I judged the webpage summary more balanced relative to its source. It covered the ML definition and all four main categories. The PDF summary included more historical and technical topics, but devoted two of five points to Halley. That left less space for generalisation and model evaluation. The higher reduction percentage only tells me how much shorter the text became.

## Part 3 — Integrate the feature into StudyBuddy

### Step 10 — Add the sidebar button

In [app.py](../../app.py), I added a sidebar button below **Take a Quiz**. The notes panel accepts a local study file or an uploaded PDF or UTF-8 TXT file. No topic entry is required.

```python
st.button("📄 Summarise My Notes", width="stretch", on_click=open_notes)
if st.session_state.notes_open:
    notes_panel()
```

| Function in app.py | Responsibility |
|---|---|
| `open_notes()` | Hide the other study materials and open the notes panel while keeping the chat |
| `extract_notes()` | Read PDF pages from memory or decode UTF-8 notes |
| `five_points()` | Use the shared prompt and check the model response |
| `generate_notes()` | Run the chosen method, track time and reuse page results within the session |
| `notes_panel()` | Show inputs, five points, performance metrics and the download button |

### Step 11 — Test the learner workflow

```powershell
python -m streamlit run app.py
```

1. Open **Summarise My Notes** and select `ml_notes.txt`. The app uses Stuff for this one-page input.
2. Click **Generate summary**, review the five points, then download the TXT file.
3. Select `ml_introduction.pdf`. Choose **Map-Reduce** and follow the progress as the app processes the pages.
4. Review the PDF summary and save it alongside the notes summary in `generated_summaries/`.
5. Choose **Upload a file** and select the local TXT file to test the upload route.

The sidebar button was the core project requirement. Uploads, method selection, metrics and downloads were additional features. With Groq selected, the app sends text to an external model when generating a summary.

## Part 4 — Day 08 deliverables

| Deliverable | What to include |
|---|---|
| GitHub | Loaders, chains, app, updated dependencies, public study materials and Day 08 documentation |
| LinkedIn | One generated summary and one sentence comparing Stuff with Map-Reduce. Tag Indian Data Club and Codebasics and include #14DaysOfAIAgents |
| Daily submission | Submit the post and project details through the challenge form |

[View the seven experiments and application screenshots](day08-results.md)

---

## Challenges I faced and how I handled them

### 1. Setup warnings

I set `USER_AGENT=StudyBuddy/0.1 (Educational ML Study Assistant)` in the local `.env` and called `load_dotenv()` before importing the web loader. The user-agent warning disappeared. The separate `langchain-community` deprecation warning remained, but all three loaders ran.

### 2. Unexpected text in the preview

The original webpage included language menus and navigation. The article filter reduced that noise, though some feedback labels remained and the title and language metadata disappeared. I also noticed words ending abruptly. The preview used `[:400]`, which can cut through a word. I verified that summarisation used the full extracted text.

### 3. Incorrect punctuation in the saved output

The PowerShell export showed garbled dashes. I corrected the saved Stuff output and used explicit UTF-8 file writing in the PDF experiment.

### 4. Incomplete responses and token limits

Page 3 stopped after part of the second bullet. Page 6 returned an empty string, so my validation stopped the run. In [day08_debug.py](../../studybuddy/day08_debug.py), I inspected the raw response before parsing it.

```python
page = documents[5]  # Sixth PDF page
prompt = summarise_prompt.invoke({"text": page.page_content})
reply = get_llm(temperature=0, max_tokens=4096).invoke(prompt)
print(reply.response_metadata.get("finish_reason"))
print(reply.usage_metadata)
```

- The first diagnostic ended with `length`. Reasoning used 888 of 1,024 completion tokens, leaving 136 for the rest of the response.
- I made the limit configurable in [llm.py](../../studybuddy/llm.py). Existing tools kept their 1,024-token default. Summarisation could request 4,096.
- The retest used 1,502 completion tokens and ended with `stop`. All five bullets were complete.

The first empty response had no saved finish reason. The later diagnostic confirmed truncation on that test call. [Compare the two tests](result_images/day08-diagnostics.txt).

### 5. Recovering work after interruption

I saved completed page summaries in `.day08-cache/` and excluded that folder from Git. I reused pages 1, 2 and 4. I regenerated page 3 because it was incomplete and page 5 because it overstated how well a model generalises. Correctly fitting training data does not guarantee correct predictions on every new example.

The first final request still hit the length limit. The script rejected it and succeeded on the second attempt without repeating the Map stage. The terminal script allows three attempts. The Streamlit app keeps a separate session cache and checks up to two generated responses.

```mermaid
flowchart TD
    A["Start page"] --> B{"Saved summary available?"}
    B -->|Yes| C["Reuse page"]
    B -->|No| D["Request summary"]
    D --> E{"Complete response and five bullets?"}
    E -->|Yes| F["Save checkpoint"]
    E -->|No| G{"Attempts left?"}
    G -->|Yes| D
    G -->|No| H["Stop and keep earlier pages"]
    C --> I["Continue processing"]
    F --> I
```
#14DaysOfAIChallenge