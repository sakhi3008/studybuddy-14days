# Day 06 — Experimental Results

## Experiment 01 — Full Conversation History

### Initial Conversation

![Initial Conversation](result_images/full-history-start.png)

### Memory Retention Test

![Memory Retention](result_images/full-history-memory.png)

### Complete Terminal Output

[View Full Conversation Transcript](full-history-transcript.txt)

### Observation

StudyBuddy successfully recalled the learner's name and
exam date after six conversation turns, with 13 messages
stored in its conversation history.


## Experiment 02 — Trimmed Conversation History

### Initial Conversation

![Initial Conversation](result_images/trimmed-history-start.png)

### Memory Retention Test

![Memory Retention Test](result_images/trimmed-history-memory.png)

### Complete Terminal Output

[View Trimmed Conversation Transcript](trimmed-history-transcript.txt)

### Observations

- Conversation history was limited to five stored messages.
- The original system message was retained.
- Older conversation messages were removed.
- StudyBuddy temporarily retained the learner's name through
  a repeated AI response.
- StudyBuddy could not recall the name or exam date
  at the final memory test.
- The chatbot's teaching persona remained consistent.

## Experimental Comparison

| Parameter | Full History | Trimmed History |
|---|---|---|
| Final Message Count | 13 | 5 |
| Name Recall | Successful | Unsuccessful |
| Exam Date Recall | Successful | Unsuccessful |
| Persona Retention | Successful | Successful |
| History Growth | Continuous | Limited |
| Earlier Context | Retained | Removed |