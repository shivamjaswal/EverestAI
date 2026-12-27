---
name: prepare-delivery
description: Prepare local Docker, Kubernetes, GitHub Actions and an optional AWS deployment runbook without provisioning.
agent: Master Agent
---
Execute the workflow documented in [the corresponding skill](../skills/prepare-delivery/SKILL.md).
Read repository-wide instructions and use the current user's input as context.
Follow the skill exactly, honor approval gates, and stop at its stated boundary.
If native delegation is unavailable, report that instead of simulating workers.
