---
name: verify-application
description: Run final automated and manual verification against accepted application requirements.
agent: Master Agent
---
Execute the workflow documented in [the corresponding skill](../skills/verify-application/SKILL.md).
Read repository-wide instructions and use the current user's input as context.
Follow the skill exactly, honor approval gates, and stop at its stated boundary.
If native delegation is unavailable, report that instead of simulating workers.
