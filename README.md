# Allegorical Life

DOI: 10.5281/zenodo.25178637

A framework developed through an AI-assisted ideation process.

## The Paper

[*Allegorical Life and Allegorical Theology: A Two-Pillar Conceptual Framework for Analyzing Autonomous Artificial Intelligence Agents*](paper/) (manuscript version 1.3.1, December 2026; preprint, not peer reviewed), in two formats:

- [`paper/allegorical-life-and-allegorical-theology-conceptual-framework.pdf`](paper/allegorical-life-and-allegorical-theology-conceptual-framework.pdf): the canonical version
- [`paper/allegorical-life-and-allegorical-theology-conceptual-framework.md`](paper/allegorical-life-and-allegorical-theology-conceptual-framework.md): Markdown rendering for reading on GitHub and for reuse; if the two differ, the PDF governs

## Provenance

The ideation transcript is archived in [`research/allegorical-life/provenance/`](research/allegorical-life/provenance/):

- `transcript.md`: readable Markdown transcript, grouped by chat
- `takeout-excerpt.json`: unmodified Google Takeout JSON slice with UTC timestamps

### Scope

The transcript is drawn from Gemini Apps activity in a Google Takeout export. It contains two chats, 25 turns in total, from 2026-12-09T07:32Z to 2026-12-10T18:14Z (UTC):

| Chat | Opening prompt | Turns |
|---|---|---|
| 1 | "Can you provide me with a definition of sentience?" | 23 |
| 2 | "How would you describe or summarize the attached document to the average person…" | 2 |

Other chats from the same period, and unrelated activity, were deliberately left out. Takeout records no chat titles, so each chat is identified by its opening prompt and chat URL. Entries Takeout records without a chat URL (such as "Cleared previous feedback") are not included. The full export, `MyActivity.json`, is account-wide and is not committed.

### Regenerating the transcript

1. Export **My Activity** (Gemini Apps only, JSON format) from [Google Takeout](https://takeout.google.com) and place `MyActivity.json` in the repo root.
2. Create a virtual environment and install the dependency: `python -m venv .venv`, then `.venv\Scripts\python.exe -m pip install markdownify`.
3. From the repo root, run `.venv\Scripts\python.exe scripts\convert_takeout.py`.

To include another chat, add a snippet of its opening prompt to `CHAT_OPENING_PROMPTS` in the script.

## Repository Layout

- `paper/`: the manuscript (PDF and Markdown)
- `research/allegorical-life/provenance/`: transcript and raw Takeout excerpt
- `scripts/convert_takeout.py`: script that produces both from `MyActivity.json`
