# Day 12 · Introduction to n8n

**StudyBuddy — Automated Revision Notes Generator**  
Indian Data Club × Codebasics · 14 Days of AI Agents

[Workflow JSON](../../n8n/day12-intro-workflow.json) · [Results and screenshots](day12-results.md)

I built a local n8n workflow that fetches a Wikipedia summary, keeps the article title and plain text, and generates three revision points. I tested it with **Transformer (deep learning)**.

## 1. Concepts I learned

| Concept | How I understand it |
|---|---|
| Workflow | A sequence of connected steps. I can inspect what went into each step and what came out. |
| Trigger | The event that starts a run. My Manual Trigger runs when I click **Execute**. Other triggers can respond to a schedule, a webhook request or a chat message. |
| Action node | A step that does work, such as fetching an article or choosing which fields to keep. |
| JSON item | One record moving through the workflow. My article arrived as one item with many fields. Keeping two fields still left one item. |
| Expression | A formula that reads data when the workflow runs. `{{ $json.title }}` reads the current item’s title. |
| Credential | A saved connection that lets a node authenticate with a service. I stored my Groq key in n8n’s credential manager. |
| Root node and sub-node | The Basic LLM Chain handles the prompt. Its Groq Chat Model sub-node supplies the model that generates the answer. |

I also learned what **IF** and **Switch** do for branching, how **Merge** combines inputs, and where **Code** can apply custom logic. This workflow needed none of those extra nodes.

## 2. Workflow diagram

```mermaid
flowchart TD
    A["Manual Trigger"] -->|Start| B["HTTP Request"]
    B -->|One Wikipedia item| C["Edit Fields"]
    C -->|title and extract| D["Basic LLM Chain"]
    E["Groq Chat Model"] -.->|Model connection| D
    D --> F(["Output · three revision points"])
```

The four main nodes pass data along the solid path. The dotted connection links the model to the chain. The final oval represents the chain’s output.

## 3. Steps I followed

### Step 1 · Start n8n locally

I used PowerShell from the StudyBuddy project root. FNM was already installed. I installed Node.js 24 once, then selected it for the current terminal.

```powershell
fnm install 24
fnm use 24
node --version
npx n8n
```

I verified Node.js `v24.24.0`, opened [the local editor](http://localhost:5678) and created my local owner account. I kept PowerShell running while working in the browser. Python’s virtual environment was unnecessary for this workflow.

### Step 2 · Create the workflow

I selected **Build a workflow**, named it **StudyBuddy - Automated Revision Notes Generator** and added **Trigger manually**. On the canvas this appeared as **When clicking ‘Execute workflow’**.

### Step 3 · Fetch the article

In **HTTP Request**, I selected **GET**, set **Authentication** to **None** and entered the challenge URL.

```text
https://en.wikipedia.org/api/rest_v1/page/summary/Transformer_(deep_learning_architecture)
```

I enabled **Send Headers** and added a `User-Agent` to identify the project.

```text
StudyBuddy/0.2 (https://github.com/sakhi3008/studybuddy-14days)
```

After **Execute step**, I opened the JSON view. The response included article metadata, image links, the plain-text summary and an HTML version.

### Step 4 · Keep only the fields I needed

In **Edit Fields**, I chose **Manual Mapping** and dragged the two input fields into their value boxes.

| Name | Type | Value |
|---|---|---|
| `title` | String | `{{ $json.title }}` |
| `extract` | String | `{{ $json.extract }}` |

I left **Include Other Input Fields** off. The output contained the full plain-text extract even though the preview showed only the beginning.

### Step 5 · Build the prompt

In **Basic LLM Chain**, I selected **Define below** as the prompt source. My prompt combined fixed instructions with two expressions. The following condensed version shows how the expressions fit into the prompt.

```text
You are StudyBuddy, a helpful Machine Learning tutor.
Turn the study material into exactly three beginner-friendly bullet points.
Use only the supplied information. Keep each point under 30 words.
Return the bullets without an introduction or conclusion.

Topic: {{ $json.title }}
Study Material: {{ $json.extract }}
```

If I change the article URL, the expressions can pick up the new title and text without editing the prompt.

### Step 6 · Connect Groq and run the chain

I clicked the **+** under **Model**, selected **Groq Chat Model**, saved a separate Groq credential for n8n and chose `openai/gpt-oss-20b`. I ran the workflow from the canvas and opened the Basic LLM Chain output to review the three points.

### Step 7 · Export the workflow

I downloaded the workflow as JSON from the workflow menu and saved it as [day12-intro-workflow.json](../../n8n/day12-intro-workflow.json). Anyone importing the workflow should connect their own Groq credential before running it.

## 4. Python and n8n compared

In Python, I connected the prompt and model in code. In n8n, I connected nodes on a canvas and checked the JSON after each step. Both approaches required me to decide what information the model should receive and how to evaluate its answer.

## 5. Challenges and notes to remember

| What I encountered | What helped |
|---|---|
| Node.js 26 was my default. | I used FNM to select Node.js 24 for n8n while keeping my default installation. |
| The optional Assistant rejected an Anthropic credential. | I closed that setup and configured Groq directly in the workflow’s model node. |
| I was unsure where to enter an expression. | Dragging a field into its value box created the mapping and showed the resolved value. |
| The chain displayed `undefined` for `$json.chatInput`. | The previous node supplied `title` and `extract`. Selecting **Define below** let me use those exact names. |
| The model panel initially displayed no output. | The model is a sub-node. Running the parent chain produced the answer. |

**Security reminder.** My initial pattern check returned `False`. Before publishing, inspect the JSON for embedded secrets and sensitive credential names. Keep API keys out of prompts, screenshots and Git.
