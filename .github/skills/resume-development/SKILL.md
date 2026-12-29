---
name: resume-development
description: Resume interrupted application development in MANUAL or AUTO mode using the approved development plan, persistent workflow state, and controlled failure recovery.
---

# Resume Development

## Objective

Resume application development from the last recorded workflow
checkpoint without losing completed work, repeating completed tasks,
or resetting development progress.

Support recovery after:

- VS Code shutdown
- Copilot chat reset
- Session interruption
- Copilot usage limit exhaustion
- Tool failures
- User-requested pause
- Application or system restart

Support both MANUAL and AUTO execution modes.

# Execution Modes

Identify the execution mode requested by the user.

Supported modes:

- MANUAL
- AUTO

If no execution mode is specified, use the current conversation's
selected mode.

If no previous mode is available, default to MANUAL.

## MANUAL Mode

In MANUAL mode:

1. Restore the project context.
2. Read the persistent workflow state.
3. Identify completed, pending, failed, and interrupted tasks.
4. Identify the requested or next ready task.
5. Verify task dependencies.
6. Execute the selected task using the orchestration workflow.
7. Perform implementation verification and quality checks.
8. Update the workflow state.
9. Report the task outcome.
10. Stop and wait for the next user instruction.

Do not automatically proceed to another task.

## AUTO Mode

In AUTO mode:

1. Restore the project context.
2. Read the persistent workflow state.
3. Identify completed, pending, failed, and interrupted tasks.
4. Identify the next ready task.
5. Verify task dependencies.
6. Execute the task using the orchestration workflow.
7. Perform implementation verification and quality checks.
8. Update the workflow state.
9. Automatically proceed to the next ready task.
10. Continue until all approved tasks are completed or a
    stopping condition is encountered.

Do not require separate user prompts for remaining approved tasks.

If the user explicitly specifies a task execution limit,
respect that limit.

# Restore Project Context

Before resuming development, read:

- docs/requirements.md
- docs/architecture.md
- docs/plan.json
- docs/verification.md
- .github/copilot-instructions.md

Read the persistent workflow checkpoint:

.ai/state.json

Read applicable scoped instructions and technical skills.

Read the orchestration skill:

.github/skills/orchestrate-development/SKILL.md

Do not assume that the previous conversation history is available.

Use approved project documents and persistent workflow state
as the primary sources of development context.

# Verify Workflow State

Check the workflow status using:

python scripts/workflow.py status

Verify:

- The workflow checkpoint exists.
- The development plan has been approved.
- The approved plan hash remains valid.
- The approved requirements and architecture hashes remain valid.
- Task IDs match the approved development plan.
- Previously recorded task progress is available.

If the checkpoint is missing or approval validation fails:

- Stop execution.
- Report the issue.
- Request human intervention.

Do not automatically create a new checkpoint.

Do not automatically reapprove changed documents.

Do not reset existing task progress.

# Inspect Existing Application

Inspect the current repository and application files.

Execute:

git status

git diff

Inspect relevant committed and uncommitted changes associated
with incomplete or interrupted tasks.

Identify:

- Existing application modules
- Completed implementation
- Partially implemented features
- Uncommitted changes
- Unexpected changes
- Missing files
- Potential conflicts

Preserve all existing user changes.

Do not overwrite or discard implementation automatically.

Do not assume that existing files prove that a task was
successfully completed.

# Identify Task Status

Classify tasks using the persistent workflow state.

## Completed Tasks

- Preserve existing completion records.
- Preserve verification evidence.
- Do not repeat completed tasks unnecessarily.
- Do not claim previous verification as newly executed verification.

If a completed task is discovered to contain a blocking defect,
report it and request a reviewed recovery or plan amendment.

Do not manually reset completed task status.

## Pending Tasks

- Verify task dependencies.
- Identify tasks that are ready for execution.
- Execute tasks according to the selected execution mode.

## Failed Tasks

- Inspect the previously recorded failure reason.
- Review relevant error messages and changed files.
- Verify the remaining retry attempts.
- Identify the responsible specialized agent.
- Retry only when the failure is understood and the task
  remains eligible for execution.

Do not blindly retry failed tasks.

## Interrupted Running Tasks

If a task is still marked as running from a previous session:

1. Inspect its partial implementation.
2. Identify already completed work.
3. Identify unfinished activities.
4. Inspect relevant code changes.
5. Review available execution and failure evidence.
6. Report the interruption to the user.
7. Request confirmation before recording the interruption
   as a failed attempt and restarting the task.

Do not automatically mark an interrupted task as complete.

Do not discard partially implemented work.

# Interrupted Task Recovery

After obtaining human confirmation, record the interrupted task
as failed using:

python scripts/workflow.py fail TASK-ID --reason "Actual interruption reason"

Use this command only when the task is still marked as running.

Verify whether the task remains eligible for retry.

Restart the task using:

python scripts/workflow.py start TASK-ID

Delegate the remaining implementation or correction to the
responsible specialized agent.

Provide:

- Existing task ID
- Original task requirements
- Approved acceptance criteria
- Previously completed work
- Partial implementation details
- Identified failure or interruption reason
- Remaining activities
- Allowed file scope
- Required quality checks

Preserve valid existing implementation.

Do not regenerate the entire feature unnecessarily.

Verify the implementation and execute all mandatory quality
checks before completing the task.

# Retry Policy

Respect the existing retry policy.

Maximum attempts per task: 3

This includes:

- Initial attempt
- First retry
- Second retry

The workflow script maintains the actual attempt count.

Do not reset retry counts when resuming development.

Do not create new task IDs to bypass retry limits.

If a task has exhausted its retry limit:

- Stop execution.
- Report the blocker.
- Preserve the existing implementation and workflow state.
- Request human intervention.

# Resume Execution

After restoring project context and resolving interrupted tasks,
delegate execution to the orchestration workflow defined in:

.github/skills/orchestrate-development/SKILL.md

Use the selected execution mode.

In MANUAL mode:

- Execute the requested or next ready task.
- Perform mandatory verification.
- Update the workflow state.
- Stop after the selected task is completed or blocked.

In AUTO mode:

- Execute the next ready task.
- Perform mandatory verification.
- Update the workflow state.
- Continue automatically with subsequent ready tasks.

Do not redefine or bypass the orchestration workflow.

All existing delegation, dependency, quality gate, and approval
rules remain applicable during resumed execution.

# Mode Switching During Resume

Allow the user to resume development using a different execution
mode from the previous session.

Examples:

- Resume previously interrupted MANUAL development in AUTO mode.
- Resume previously interrupted AUTO development in MANUAL mode.

Changing execution mode must not modify:

- Approved requirements
- Approved architecture
- Approved development plan
- Completed task records
- Retry counts
- Verification evidence
- Workflow history

Resolve any interrupted running task before switching execution
strategy and starting another task.

# Progress Reporting

Before resuming execution, provide a recovery summary containing:

- Selected execution mode
- Total approved tasks
- Completed tasks
- Pending tasks
- Ready tasks
- Failed tasks
- Interrupted running tasks
- Tasks with exhausted retry attempts
- Overall development progress
- Existing blockers
- Recommended next task

After each resumed task, report:

- Task ID
- Responsible specialized agent
- Task outcome
- Changed files
- Actual verification evidence
- Code review results
- Quality check results
- Remaining tasks
- Next ready task

In AUTO mode, continue automatically after reporting progress
unless a stopping condition is encountered.

# Stopping Conditions

Stop resumed execution when:

- The requested task is completed or blocked in MANUAL mode.
- All approved tasks are completed in AUTO mode.
- The user-specified execution limit is reached.
- The persistent workflow checkpoint is missing.
- Approved document hash validation fails.
- An interrupted task requires human confirmation.
- Human approval is required.
- A critical blocker is encountered.
- A retry limit is exhausted.
- Required tools or prerequisites are unavailable.
- No ready tasks remain but incomplete tasks still exist.
- The user requests a pause or stop.
- Session or tool limits prevent further execution.

Do not claim application completion when unfinished, failed,
or blocked tasks remain.

# Restrictions

- Do not reset persistent workflow state.
- Do not manually modify .ai/state.json.
- Do not discard existing application changes.
- Do not repeat completed tasks unnecessarily.
- Do not reset retry counts.
- Do not bypass task dependencies.
- Do not bypass mandatory quality checks.
- Do not fabricate verification evidence.
- Do not modify approved documents without human approval.
- Do not automatically reapprove an invalidated plan.
- Do not deploy or provision cloud resources without approval.
- Do not assume previous execution was successful.

Apply these restrictions equally to MANUAL and AUTO modes.
