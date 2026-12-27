---
name: resume-development
description: Resume after chat reset or interruption using the persisted plan and task state.
---
# Resume Development

Read docs/requirements.md, docs/architecture.md and docs/plan.json. Run
python scripts/workflow.py status; verify approval hash and inspect git diff.
Summarize completed, failed, ready and running tasks. If a task is running
from a terminated session, inspect its partial changes; ask permission
before recording interrupted failure and retrying. Never reset state or
discard changes silently. Continue only with user-specified number of
approved ready tasks, using the orchestration workflow.
