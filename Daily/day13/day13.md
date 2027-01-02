# Day 13 · Building StudyBuddy v0.3 in n8n

**2 January 2027** · [Workflow JSON](../../n8n/day13-studybuddy-agent.json) · [Test results and screenshots](day13-results.md)

I built a study assistant that chooses whether to look up a fact, calculate an answer or use our conversation history. I tested all three behaviours in one chat.

## What I learned

On Day 12, every run followed the same steps. It fetched a Wikipedia summary, kept the title and extract, then generated three revision points. On Day 13, the question determined which steps the agent took.

**My rule of thumb** — Use a fixed workflow when the steps are predictable. Use an agent when the next step depends on the question or on a tool’s result.

| Component | What it does in StudyBuddy |
|---|---|
| Chat Trigger | Starts a run when I send a message. It supplies the message and session ID. |
| AI Agent | Uses the model and my instructions to choose a tool or reply directly. It can try another search after a poor result. |
| Groq Chat Model | Interprets the question, requests tools and writes the reply. |
| Simple Memory | Supplies recent exchanges from the same chat so I can ask follow-up questions. |
| Wikipedia | Looks up background information, authors and dates. |
| Calculator | Evaluates arithmetic expressions such as `512*512`. |

## How I built it

### 1. Start n8n locally

I used Node.js 24 in PowerShell. The Python environment was unnecessary for this workflow.

```powershell
fnm use 24
node --version
npx n8n
```

I kept the terminal running, opened [the local editor](http://localhost:5678) and created **StudyBuddy v0.3 - AI Study Agent**.

### 2. Connect the chat to the agent

I selected **Chat → On new Chat event** and kept public access off. I connected **When chat message received** to **AI Agent**. For the prompt source, I kept **Connected Chat Trigger Node**. The expression `{{ $json.chatInput }}` reads the message I just sent.

### 3. Define StudyBuddy’s behaviour

Under **AI Agent → Options → Add Option → System Message**, I set the assistant’s role and tool rules. Here is a condensed version.

```text
You are StudyBuddy, a friendly machine learning tutor for beginners.
Use Wikipedia for background facts, researchers, discoveries and dates.
Use Calculator for arithmetic. Use memory for earlier study topics.
Skip external tools for greetings and questions answered by chat history.
Acknowledge missing information instead of guessing.
Keep explanations under 150 words and end each with one short question
to check understanding.
```

### 4. Attach the model, memory and tools

| Agent port | Configuration |
|---|---|
| Chat Model | Groq Chat Model with my saved Groq credential and `openai/gpt-oss-20b` |
| Memory | Simple Memory with **Connected Chat Trigger Node** and `{{ $json.sessionId }}` |
| Context Window Length | `5` past interactions |
| Tool | Wikipedia and Calculator, each connected directly to the agent |

![StudyBuddy agent with model, memory and both tools](result_images/ai-agent-workflow.png)

[View Simple Memory settings](result_images/simple-memory-configuration.png)

### 5. Test and export

I sent four messages through **Open chat** in the same session. Under **Logs**, I selected each tool to compare its input and output with the final reply.

1. **Introduction** — StudyBuddy acknowledged my topic without calling either tool.
2. **Factual lookup** — Wikipedia failed once, returned an unrelated result, then found the paper. The reply still contained a conference numbering error.
3. **Calculation** — Calculator returned 262,144 cells for a 512 × 512 matrix.
4. **Recall** — StudyBuddy remembered attention mechanisms without another lookup.

I exported the workflow through the workflow menu and saved it as `n8n/day13-studybuddy-agent.json`.

## Challenges and notes to remember

- **Startup warnings.** The database connection recovered. The internal Python runner was unavailable, but the nodes I used ran successfully. I did not need a Python Code node.
- **Search failed on the first attempt.** The error mentioned a missing `search` property. The logs did not establish why. The agent changed its query without manual intervention.
- **A successful lookup can be irrelevant.** One search returned an article about ADHD. Searching the exact paper title worked better in this run.
- **Check extra facts.** I compared the generated conference number with the original paper. The [results](day13-results.md) record the correction.
- **Memory has limits.** I tested recall within one session. I did not test retention after a restart.
- **Protect credentials.** Review exported JSON and screenshots before sharing. Keep secret keys out of Git and reconnect credentials when importing the workflow elsewhere.


### Securing n8n Workflow Exports

Exported n8n workflows can contain internal identifiers
and credential references.

Before publishing workflows to GitHub, I:

- Created backups outside the repository.
- Removed credential references and instance identifiers.
- Removed the Chat Trigger webhook identifier.
- Checked for common API key and authentication patterns.
- Verified JSON syntax and node counts after sanitisation.
- Removed session identifiers from screenshots.

The original workflows remained unchanged inside n8n.

Users importing these workflows must configure their own
Groq credentials.