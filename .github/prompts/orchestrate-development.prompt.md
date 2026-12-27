---
name: orchestrate-development
description: Execute an approved task plan with named subagents, status checkpoints, quality evidence and bounded retries.
agent: Master Agent
---
Execute the workflow documented in [the corresponding skill](../skills/orchestrate-development/SKILL.md).
Read repository-wide instructions and use the current user's input as context.
Follow the skill exactly, honor approval gates, and stop at its stated boundary.
If native delegation is unavailable, report that instead of simulating workers.
