# Agent log (Layer 6)

A record of every task handed to an AI agent on this repo: what was asked,
what it did, and what had to be fixed. It's the evidence behind
"AI-assisted testing" on the CV, and good interview material.

## Ground rules

- **Agents get chores, not learning.** The S, T, U and W steps in LEARNING.md
  are Colin's to write. Agents get tasks he already knows how to do, or
  tasks outside the learning plan.
- **Every task is written like a ticket:** goal, what "done" means (a command
  that must pass), and what not to touch.
- **The tests are the safety net.** A task isn't done because the agent says
  so; it's done when the "done" command passes and the diff has been reviewed.
- **Its own branch, reviewed like a pull request.** Nothing goes straight to main.
- **No secrets.** API keys live in environment variables, never in the repo
  or in a prompt.

## Task template

Copy this for each task, newest at the top.

```
### A1-<n> · <short title> · <date>
Agent:     Claude Code in VS Code (or: my data_question_agent, Claude GitHub Action)
Branch:    agent/<short-name>
Ticket:    <the exact text you gave the agent>
Done when: <command that must pass, e.g. pytest -m data>
Don't touch: <folders/files>

What it did:
-
What I had to fix or push back on:
-
Time saved, honestly:
What I'd write differently in the ticket next time:
```

## Tasks

(none yet: the first one comes after S1–S2)
