---
name: orchestrate-development
description: Execute an approved development plan in MANUAL or AUTO mode using specialized subagents, persistent checkpoints, quality gates, and controlled retries.
agent: Master Agent
argument-hint: "Execution mode: MANUAL or AUTO, followed by optional task ID or instructions"
---

# Orchestrate Development

Execute the workflow documented in
[Orchestration Skill](../skills/orchestrate-development/SKILL.md).

Read the repository-wide instructions, approved project documents,
and applicable skills.

Use the current user's input to determine the execution mode
and requested development scope.

## MANUAL Mode

When the user selects MANUAL:

- Execute the requested task from the approved development plan.
- If no task is specified, execute the next ready task.
- Delegate to the responsible specialized agent.
- Verify implementation and acceptance criteria.
- Perform independent code review when applicable.
- Execute mandatory quality checks.
- Handle failures within the configured retry limits.
- Update the persistent workflow state.
- Report the task outcome.
- Stop and wait for the next user instruction.

## AUTO Mode

When the user selects AUTO:

- Read the complete approved development plan.
- Identify the next ready task.
- Delegate to the responsible specialized agent.
- Verify implementation and acceptance criteria.
- Perform independent code review when applicable.
- Execute mandatory quality checks.
- Handle failures within the configured retry limits.
- Update the persistent workflow state.
- Automatically proceed to the next ready task.
- Continue until all approved tasks are completed or a
  stopping condition is encountered.

Do not require separate user prompts for individual development
tasks or stages in AUTO mode.

## Default Execution Mode

If no execution mode has been selected, use MANUAL mode.

Retain the currently selected execution mode during the
conversation unless the user explicitly changes it.

## Common Rules

- Follow the Master Agent instructions.
- Follow the orchestration skill.
- Respect approved task dependencies.
- Use actual specialized subagent invocation.
- Preserve persistent workflow state.
- Do not repeat completed tasks unnecessarily.
- Respect mandatory human approval checkpoints.
- Do not modify the approved development plan without approval.
- Do not bypass quality gates or retry limits.
- Do not fabricate delegation or test results.
- If native delegation is unavailable, stop and report
  the limitation instead of simulating workers.
- Do not provision cloud resources or deploy without approval.

Follow the selected execution mode until completion or until
a stopping condition defined in the orchestration skill occurs.
