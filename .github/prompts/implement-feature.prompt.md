---
name: implement-feature
description: Implement a single approved application feature or task through the orchestration workflow.
agent: Master Agent
---
Execute the workflow documented in [the corresponding skill](../skills/implement-feature/SKILL.md).
Read repository-wide instructions and use the current user's input as context.
Follow the skill exactly, honor approval gates, and stop at its stated boundary.
If native delegation is unavailable, report that instead of simulating workers.
