---
name: orchestrate-development
description: Execute an approved task plan with named subagents, status checkpoints, quality evidence and bounded retries.
---
# Orchestrate Development

Master runs python scripts/workflow.py status and identifies ready tasks.
Read requirements, design, and the approved plan. Do not modify approved plan
after approval; plan change invalidates the hash. Use only approved tasks.
Run python scripts/workflow.py start TASK-ID, then delegate to named owner
with context, scope and acceptance. Inspect returned artifacts and git diff.
Request independent Reviewer Agent review for code changes; resolve blocking
findings before completion. Run python scripts/workflow.py complete TASK-ID
--evidence "Concise actual evidence and review outcome". It executes all
approved checks; a failure records FAILED. If a worker fails before checks,
use workflow.py fail TASK-ID --reason "Actual reason". Retry using start
only when failure is understood; max three attempts. A task without automated
checks can only be complete with manual evidence and is clearly labeled.
Default to one task at a time; for each run honor the user's requested task
limit (one if unspecified). Stop for approval, blockers or retry exhaustion.
Never claim tests passed without observed output. Show status and next task.
