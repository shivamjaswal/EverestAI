---
name: design-architecture
description: Produce architecture, API/data contracts, and an executable task dependency plan after requirements approval.
---
# Design Architecture

Ask Master to confirm approved requirements. Delegate architectural design to
Architect Agent and database design to Database Agent as needed. Record
stack/version pins, folder structure, decisions, API paths/methods/statuses,
schema, migrations, security approach, test strategy, and exact local commands
in docs/architecture.md. Generate docs/plan.json according to README and
scripts/workflow.py. Break into bounded tasks including skeleton, vertical
slices, tests, delivery assets and final verification. Each task has one owner,
scope, acceptance, dependencies, and reviewed check commands. Final
verification depends transitively on all tasks. Prefer simple sequential
dependencies and a modular monolith. Validate plan with workflow.py validate.
Do not write app source. Stop for human approval via workflow.py approve.
