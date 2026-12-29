---
name: orchestrate-development
description: Execute an approved development plan in MANUAL or AUTO mode using specialized subagents, task dependencies, persistent checkpoints, quality gates, and controlled retries.
---

# Orchestrate Development

## Objective

Coordinate the execution of an approved software development plan
using the Master Agent and specialized subagents.

Ensure that all tasks follow approved requirements, architecture,
dependencies, acceptance criteria, and quality standards.

Support both controlled manual execution and automated end-to-end
application development.

# Execution Modes

Identify the execution mode selected by the Master Agent.

Supported modes:

- MANUAL
- AUTO

If no execution mode has been selected, default to MANUAL.

Both modes use the same approved development plan, specialized
agents, instructions, skills, and persistent workflow state.

## MANUAL Mode

In MANUAL mode:

1. Identify the task requested by the user.
2. If no task is specified, select the next ready task.
3. Verify task dependencies.
4. Execute the selected task.
5. Perform implementation verification.
6. Perform code review when applicable.
7. Execute mandatory quality checks.
8. Handle failures within the configured retry limits.
9. Update the persistent workflow state.
10. Report the task outcome.
11. Stop and wait for the next user instruction.

Do not automatically proceed to another task in MANUAL mode.

## AUTO Mode

In AUTO mode:

1. Read the complete approved development plan.
2. Identify the next ready task.
3. Verify task dependencies.
4. Execute the selected task.
5. Perform implementation verification.
6. Perform code review when applicable.
7. Execute mandatory quality checks.
8. Handle failures within the configured retry limits.
9. Update the persistent workflow state.
10. Identify the next ready task.
11. Automatically repeat the execution process.

Continue until all approved tasks are completed or a stopping
condition is encountered.

Do not stop after completing an individual task or development
stage.

Do not require additional user prompts for routine activities
within the approved development plan.

If the user explicitly specifies an execution limit, respect it.

# Required Project Context

Before execution, read:

- docs/requirements.md
- docs/architecture.md
- docs/plan.json
- .github/copilot-instructions.md

Read applicable scoped instructions and technical skills based
on the selected task.

Verify that the business requirements, architecture, and
development plan have been approved.

Do not modify approved documents after approval.

Changes to approved documents invalidate their approval hashes
and require human review and reapproval.

Use only tasks defined in the approved development plan.

# Workflow Initialization

Check the current workflow status using:

python scripts/workflow.py status

Identify:

- Completed tasks
- Pending tasks
- Ready tasks
- Running tasks
- Failed tasks
- Tasks with exhausted retries

Verify that the workflow checkpoint exists and the approved
document hashes remain valid.

If the workflow has not been approved, stop and request
human approval.

Do not run the approval command on behalf of the user.

# Task Selection

Select tasks according to the approved development plan and
current execution mode.

A task is ready only when:

- It belongs to the approved development plan.
- All its dependencies are completed.
- It is eligible for execution or retry.
- Its retry limit has not been exhausted.

Do not start a task while another task is running.

Do not skip mandatory task dependencies.

Do not repeat completed tasks unnecessarily.

Default to sequential task execution.

Independent read-only research may be delegated in parallel,
but overlapping file-writing assignments are prohibited.

# Task Execution Workflow

For every selected task, follow the workflow below.

## Step 1: Start Task

Start the selected task using:

python scripts/workflow.py start TASK-ID

Verify that the task has entered the running state.

Do not delegate implementation if the start command fails.

## Step 2: Delegate Task

Invoke the specialized agent assigned to the task in the
approved development plan.

Provide the agent with:

- Task ID
- Requirement IDs
- Task description
- Task dependencies
- Relevant project files
- Approved architecture
- Applicable instructions
- Applicable skills
- API and database contracts
- Allowed file scope
- Acceptance criteria
- Required validation commands
- Expected deliverables

Use actual native subagent invocation.

Do not simulate or falsely claim subagent execution.

If delegation is unavailable, stop and report the limitation.

## Step 3: Verify Agent Output

Inspect the specialized agent's returned results.

Verify:

- Task status
- Changed files
- Implementation correctness
- Compliance with approved requirements
- Compliance with approved architecture
- Compliance with allowed file scope
- Acceptance criteria
- Test results
- Reported blockers
- Reported risks

Inspect the actual application files and git diff.

Do not rely solely on the specialized agent's summary.

Do not mark incomplete implementation as successful.

## Step 4: Independent Code Review

For tasks that generate or modify application code, invoke
Reviewer Agent for independent verification.

Review:

- Functional correctness
- Code quality
- SOLID principles
- Security
- Authentication and authorization
- Input validation
- Exception handling
- Data integrity
- Maintainability
- Performance considerations
- Test coverage

Identify blocking and high-severity issues.

Resolve blocking findings before completing the task.

Delegate confirmed corrections to the responsible specialized
agent.

Keep corrections within the approved task scope.

Do not approve implementation merely because code was generated.

## Step 5: Execute Quality Checks

Complete the task using:

python scripts/workflow.py complete TASK-ID --evidence "Actual implementation and review evidence"

The workflow script executes the approved task checks.

Verify the actual command results and exit codes.

If mandatory checks pass and all acceptance criteria are
satisfied, the task may be marked complete.

If a task has no automated checks, completion is allowed only
when the approved plan permits manual verification.

Record actual manual verification evidence.

Clearly distinguish manual verification from automated test results.

Never fabricate test results, evidence, or successful execution.

## Step 6: Update Workflow State

Verify the updated workflow status using:

python scripts/workflow.py status

Confirm that the task outcome has been recorded correctly.

Never modify the persistent workflow state manually.

Only the Master Agent is responsible for workflow state changes.

Specialized agents must not modify workflow state or approval
records independently.

## Step 7: Report Task Outcome

Report:

- Current execution mode
- Task ID
- Task description
- Responsible specialized agent
- Changed files
- Acceptance criteria results
- Code review results
- Quality check results
- Retry attempts
- Task status
- Overall development progress
- Next ready task
- Outstanding blockers

## Step 8: Determine Next Action

If execution mode is MANUAL:

- Stop after the selected task is completed or blocked.
- Report the next ready task.
- Wait for the next user instruction.

If execution mode is AUTO:

- Check the updated workflow state.
- Identify the next ready task.
- Automatically execute that task.
- Repeat the complete task execution workflow.

Do not require another user prompt to continue in AUTO mode.

# Failure Handling

If a specialized agent fails before quality checks are executed,
record the actual failure using:

python scripts/workflow.py fail TASK-ID --reason "Actual failure reason"

Use this command only if the task is still in the running state.

If the complete command has already recorded a failed quality
check, do not record the same failure again.

For every failure:

1. Inspect the actual error.
2. Identify the root cause.
3. Verify the current workflow state.
4. Identify the responsible specialized agent.
5. Determine whether the correction is within approved scope.
6. Restart the same task when eligible.
7. Delegate the correction.
8. Verify the updated implementation.
9. Perform independent code review when applicable.
10. Execute the approved quality checks again.
11. Record the actual result.

Do not blindly retry without understanding the failure.

Do not bypass failed tests or quality checks.

Do not weaken acceptance criteria to achieve completion.

# Retry Policy

Maximum attempts per task: 3

This includes:

- Initial attempt
- First retry
- Second retry

Use the same task ID for every attempt.

Restart an eligible failed task using:

python scripts/workflow.py start TASK-ID

The workflow script maintains the attempt count.

Do not create replacement task IDs to bypass retry limits.

If a task reaches the maximum attempt limit:

- Stop execution.
- Report the actual failure.
- Preserve completed work.
- Request human intervention.

Dependent tasks must remain blocked until their required
dependencies are successfully completed.

# Mode Switching

Allow the Master Agent to switch between MANUAL and AUTO modes
between tasks.

When changing execution mode:

1. Read the current workflow state.
2. Check for any running task.
3. Complete or safely resolve the running task.
4. Preserve completed tasks and their verification evidence.
5. Continue using the newly selected execution mode.

Do not reset task progress, approval records, retry counts,
or workflow history.

# Interrupted Execution

If development was interrupted by session limits, tool failures,
application shutdown, or user intervention:

1. Read the approved development plan.
2. Read the persistent workflow state.
3. Inspect the current git diff.
4. Identify incomplete or interrupted tasks.
5. Verify previously recorded task results.
6. Identify the next ready task.
7. Confirm the requested execution mode.

If a task remains in the running state:

- Inspect partial implementation changes.
- Report the interruption.
- Obtain human confirmation before recording the failure
  and restarting the task.

Never silently mark an interrupted task as complete.

Resume using the existing workflow state.

# Human Approval Requirements

Stop execution and request human approval when:

- Business requirements are not approved.
- Architecture or development plan is not approved.
- Approved documents have changed.
- A major architectural change is required.
- A new business requirement is introduced.
- Task scope needs to be expanded.
- A destructive operation is required.
- External deployment is required.
- Cloud infrastructure must be provisioned.
- A paid service must be used.
- A production release is required.

Do not self-approve.

AUTO mode does not override mandatory human approval requirements.

# Stopping Conditions

Stop execution when:

- The selected task is completed in MANUAL mode.
- All approved tasks are completed in AUTO mode.
- The user-specified execution limit is reached.
- Human approval is required.
- A critical blocker is encountered.
- The retry limit is exhausted.
- A required tool or dependency is unavailable.
- No ready tasks remain but incomplete tasks still exist.
- Approved requirements or architecture must change.
- The user requests a pause or stop.
- Session or tool limits prevent further execution.

When no ready tasks remain, inspect the workflow state.

Distinguish a successfully completed plan from a blocked plan.

Do not claim application completion when unfinished,
failed, or blocked tasks remain.

# Completion

When all approved tasks are successfully completed:

1. Verify the final workflow status.
2. Confirm all mandatory quality checks have passed.
3. Confirm all approved acceptance criteria are satisfied.
4. Verify the final application testing results.
5. Confirm blocking review findings have been resolved.
6. Verify the required documentation is available.
7. Report application execution instructions.
8. Report known limitations and outstanding non-blocking issues.

Provide a final development summary.

Clearly distinguish successful local application development
from actual cloud or production deployment.

# Restrictions

- Do not invent business requirements.
- Do not modify the approved development plan without approval.
- Do not bypass task dependencies.
- Do not manually modify workflow state.
- Do not bypass quality gates.
- Do not fabricate test results.
- Do not falsely claim subagent invocation.
- Do not modify unrelated files.
- Do not repeat completed tasks unnecessarily.
- Do not exceed configured retry limits.
- Do not expose credentials or secrets.
- Do not execute destructive or unreviewed commands.
- Do not deploy or provision cloud resources without approval.
- Do not treat workflow approval as a security boundary.

Apply these restrictions equally to MANUAL and AUTO modes.
