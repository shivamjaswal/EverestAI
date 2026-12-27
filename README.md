# Reusable AI development template

A business-independent starting repository for GitHub Copilot-assisted
software development. Recommended default: Java 21, Spring Boot/Maven,
React/TypeScript/Vite, MySQL, Docker, Kubernetes, GitHub Actions and optional AWS.
The product's actual source code is deliberately absent.

## What this implements

- Master Agent and seven reusable specialists; native Copilot task delegation.
- Requirements/design approval before application code.
- A local dependency plan, SHA-256 approval of plan and design documents,
  persistent task checkpoints, real command exit-code checks, and three
  attempts per task before escalation.
- A human-in-the-loop workflow. The script is a single-writer state machine,
  not a security sandbox or a standalone AI orchestrator. It does not invoke
  Copilot, schedule agents, or monitor sessions automatically. The Master Agent
  calls it. Review tool activity, file diffs, commands and evidence yourself.
- No LangGraph, API key, or separate paid orchestration service required.
  Copilot usage, model requests and cloud deployments may have costs.
- Prompt files are optional legacy wrappers. In current VS Code Copilot
  harness sessions, use the skills or natural-language prompts below; the
  older Local harness supports .prompt.md slash commands and is deprecated.
  The current Copilot harness uses native delegation (task); no Local-only
  agents allowlist or runSubagent identifier is required.

## Prerequisites (Windows or Unix)

Install/update VS Code and GitHub Copilot; sign in and confirm Agent access.
Install Git, Python 3.10+ (3.12 recommended), Java 21 JDK, Maven (or use
the generated Maven wrapper), a supported Node.js LTS release, npm, and Docker
with Compose. Install kubectl and KIND only if doing local Kubernetes.
AWS CLI/account are optional for eventual AWS deployment. Confirm Docker
Desktop licensing for your usage; this template makes no licensing guarantee.

Check locally in a VS Code terminal:

    git --version
    python --version
    java -version
    mvn -version
    node --version
    npm --version
    docker --version
    docker compose version

If Windows has only the Python launcher, substitute `py -3` for `python`
in every terminal command below and tell the Master Agent to do the same.
Use PowerShell or a shell appropriate to your OS. Review any command before
allowing Copilot to execute it.

## Step-by-step: exact Copilot prompts

Every boxed prompt below is plain text to paste into GitHub Copilot Chat,
with **Master Agent** selected, unless otherwise specified. Replace the
bracketed product/task fields with real inputs. Use one chat for continuity;
the checkpoint lets you resume in a new chat. If you want to use a skill
directly, type "/" and select its name if shown. Natural-language prompts
explicitly reference the corresponding skill path and work without a slash
command. Do not run legacy .prompt.md slash commands in the new Copilot harness.

### 1. Create a repository and open it

Extract the supplied ZIP. In GitHub create a private repository named
`ai-development-template` (do not initialize with a README). Open the extracted
folder at its root in VS Code. In the terminal:

    git init
    git add .
    git commit -m "Initialize reusable AI development framework"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/ai-development-template.git
    git push -u origin main

Replace YOUR-USERNAME; use the actual origin URL and authenticate normally.
Do not commit secrets. In GitHub repository Settings, enable Template
repository. For each application, use the repository's "Use this template"
option to create a NEW repo and clone it, then open the new root in VS Code.
You may skip the remote setup and simply copy the extracted folder into a new
local Git repo. Never put product-specific requirements into the reusable base.

### 2. Validate the framework and verify actual agent discovery

Terminal, from the new project root:

    python -m unittest discover -s tests -v

The empty plan intentionally fails validation until design is complete.

Open Chat, select the **Copilot** harness (not Local), and run
"Chat: Open Customizations" from Ctrl+Shift+P. Verify Master Agent and the
seven workers under Agents, the instructions and skills. Check that the
Master has delegation and workspace tools enabled; if a tool isn't shown,
update VS Code/Copilot and consult the customization diagnostics. Keep normal
terminal/edit approvals on. File detection alone does not prove delegation.

Select Master Agent. Paste:

```text
Perform a read-only orchestration smoke test. Read .github/copilot-instructions.md.
Use the actual native subagent tool to delegate to Reviewer Agent: inspect the repository structure and report three observations without editing or executing any commands. Report the exact worker used and its returned findings. Do not create application code or state. If delegation is unavailable, stop and tell me what is missing.
```

Inspect the activity: a real named subagent call should appear, not simply
the Master's claim. For a manual fallback, select the named worker yourself,
paste its bounded assignment, then return to Master with its results. That
fallback is manual, not automated orchestration.

### 3. Give the business requirement (no code)

Choose your actual product. Replace the bracketed brief:

```text
Use .github/skills/analyze-requirements/SKILL.md. I want to build [PRODUCT NAME]. Here is my business requirement: [DESCRIBE USERS, FEATURES, PAGES, BUSINESS RULES, AND CONSTRAINTS]. Use the default Spring Boot, React and MySQL stack unless a requirement conflicts. Analyze and document requirements in docs/requirements.md. Give each requirement a stable ID and measurable acceptance criteria. Ask me about unclear rules. Do not design or generate code yet. Wait for my approval.
```

Example only (use if you want to build the small Employee Management product):

```text
Use .github/skills/analyze-requirements/SKILL.md. Build an Employee Management application for a single organization. It has exactly four pages: Login, Employee List, Add Employee, and Employee Details. An authenticated administrator may list, search, create, and view employees. An employee has a unique email, name, department and joining date. Validate input server-side. No public signup, employee editing/deletion, payroll or external integrations in version 1. Use a secure local admin provisioning method, not hardcoded credentials. Use Java 21, Spring Boot, React TypeScript and MySQL. The application must run locally and be prepared for containerization. Ask about missing details, document requirements and acceptance criteria only, and wait for my approval.
```

Answer the Agent's questions with real decisions. After you review the
requirements document and agree with it, paste:

```text
I approve the requirements in docs/requirements.md. Record the approval and remove all draft placeholders. Preserve the approved requirement IDs. Do not write application source yet.
```

### 4. Architecture and planning

```text
Use .github/skills/design-architecture/SKILL.md. Delegate architecture and database design to Architect Agent and Database Agent. Read the approved requirements. Propose a modular monolith unless justified otherwise, exact compatible Java/Spring Boot/Node/React/MySQL versions, folder structure, data model, API contracts, security, frontend flows, tests, and deployment design. Create docs/architecture.md and docs/plan.json with dependency-ordered, bounded tasks, file scopes, requirement IDs, acceptance criteria, owner, and real executable checks. Target my operating system for the checks. Include scaffolding, tested vertical feature slices, delivery preparation and a final verification task. Validate the plan. Mark the documents ready for my review, not self-approved. Do not generate application source code.
```

Review the documents, especially the commands in docs/plan.json, security,
scope, API contracts, dependencies and proposed versions. Request any changes.
The final verification task must depend transitively on every earlier task.
When satisfied, ensure there are no TBD/draft placeholders; ask Master
to resolve them before approval. Run the commands yourself:

    python scripts/workflow.py validate
    python scripts/workflow.py approve
    python scripts/workflow.py status

The approve command creates .ai/state.json and records the bytes of the
approved plan, requirements, and architecture. It is intended to be called
by the human, not by the agent. After approval do not edit these documents
without a new review and approval. This is a workflow convention, not a
permission boundary.

### 5. Scaffold the application

```text
I have approved the architecture and run the workflow approve command myself. Use .github/skills/orchestrate-development/SKILL.md. Read the current checkpoint and select the first ready scaffolding task. Delegate to its named owner, implement only that task, inspect the changes, and run its approved checks through workflow.py complete. Stop after one task. Report the actual worker, files, commands, results and next ready task.
```

Depending on the plan, Spring Boot and React skeletons may be separate tasks.
Continue with the next-task prompt below until both are ready. Prefer not to
generate an entire application as a single unreviewable change.

### 6. Implement backend/database and frontend vertical slices

For every ready planned task, paste:

```text
Use .github/skills/orchestrate-development/SKILL.md. Execute exactly ONE ready task from the approved plan. Follow its dependencies, invoke the named specialized agent, inspect actual changes and test results, involve Reviewer Agent for code, and complete it only using the approved checks. On failure diagnose and retry within the three-attempt limit. Stop after completing or blocking this task and show the next ready task.
```

Or target a specific ready task:

```text
Use .github/skills/implement-feature/SKILL.md. Implement only task [TASK-ID] from docs/plan.json. Check that its dependencies are complete first. Delegate to the task owner, enforce its approved scope and acceptance criteria, run checks and independent review, and record the real outcome. Do not start another task.
```

Repeat until the backend and frontend business features are implemented.
Review diffs and commit verified changes yourself when appropriate. Do not
change scope just because a generated UI suggests an additional feature.

### 7. Test and review each slice

The orchestration skill already asks for checks and independent review.
If you need an extra read-only review between tasks, paste:

```text
Delegate to Reviewer Agent to perform a read-only review of the latest feature changes against the approved requirements and architecture. Check correctness, authentication/authorization, validation, data integrity, error handling and test coverage. Report blocking findings with file locations. Do not modify code or claim tests were run. Route confirmed defects back to the owning agent within the approved task scope.
```

If a task fails, the script records it and prevents dependents from starting.
If a completed task is later found defective, do not silently mark it ready:
stop to review an amended plan (see recovery section).

### 8. Prepare Docker, Kubernetes and CI

When the DevOps task is ready:

```text
Use .github/skills/prepare-delivery/SKILL.md. Execute the approved DevOps task through the Master workflow. Create backend and frontend Dockerfiles, a local Compose environment including MySQL, Kubernetes manifests for local testing, and GitHub Actions application build/test checks. Include .env.example without secrets and docs/runbook.md with exact local start/stop, validation, rollback and cleanup commands. Validate the files using the approved commands. Do not push images, provision AWS, use a remote Kubernetes cluster, or spend money.
```

Follow the resulting runbook. For local Kubernetes, use a named local
KIND cluster and verify the current context; don't accidentally apply to
a remote cluster. If cloud is not needed, stop at local application.
Remember CI credentials, registry permissions, deployment workflows and
AWS resources are project-specific and must be reviewed.

### 9. Final testing and application verification

After other tasks are complete:

```text
Use .github/skills/verify-application/SKILL.md. Execute the approved final verification task with Testing Agent. Map every functional and non-functional requirement to automated tests or documented manual checks. Run the approved backend, frontend and integration/build checks, inspect security review, and update docs/verification.md with exact commands/exit codes plus manual checks and actual limitations. Finish only when all acceptance criteria are satisfied; report any blockers instead of marking them complete.
```

Check the terminal:

    python scripts/workflow.py status
    git status

All tasks must be complete, with evidence. Review docs/verification.md and
actually perform the documented local smoke tests. A completed checkpoint
does not prove that a production deployment has occurred.

### 10. Start the complete application locally

```text
Read docs/runbook.md. Explain and show the exact commands to start the completed application locally (database, Spring Boot, React), the URLs to open, how to initialize test/admin data safely, how to verify the four or other required pages, and how to stop it. Do not run privileged or remote commands. Highlight any prerequisites or tests that were not completed.
```

Use the actual generated ports/commands from the runbook; they are not assumed
by the template. If needed, ask the Master to run local commands after review.

### 11. Optional GitHub and AWS deployment (separate approval)

Only when local checks are green and you want deployment:

```text
Delegate to DevOps Agent for a deployment plan ONLY. Compare appropriate AWS options for this project's approved architecture, including EKS if managed Kubernetes is actually required, simpler container options if it is not, expected ongoing costs, IAM/OIDC, networking, database and secrets, observability, rollback and cleanup. Show the exact proposed commands and GitHub Actions changes. Do not create or change any AWS resources, push images, or deploy. Wait for my decision and approval of the costs and actions.
```

Review current AWS pricing and permissions yourself. Approve a particular
deployment plan, target/account/region and cost before asking the agent to
execute. The framework does not preconfigure an AWS account or deploy.

### 12. Resume another day / interruption

```text
Use .github/skills/resume-development/SKILL.md. Read the approved documents, checkpoint and current git diff. Summarize completed, failed, ready and interrupted tasks. If an old task was interrupted, report the partial changes and ask before recording failure/retrying. Do not reset the state, change the plan or claim tests passed. After the summary, execute at most one ready task if no approval or recovery is needed.
```

## Approved plan format

The empty docs/plan.json is filled by the Architect/Master for each project.
The following is an illustrative format only, not a real product plan.
Checks are argument arrays, not shell command strings; the exact sequence is
chosen for your OS and project. Review the commands before approval.
An implementation or verification task requires nonempty checks.
Documentation-only tasks may have no checks but still need manual evidence.
The final task is the only `verification` task, belongs to Testing Agent,
and must depend transitively on every other task.

```json
{
  "version": 1,
  "tasks": [
    {
      "id": "T-001",
      "title": "Implement an approved backend slice",
      "owner": "Backend Agent",
      "kind": "implementation",
      "requirements": ["FR-001"],
      "scope": ["backend/**"],
      "depends_on": [],
      "acceptance": ["The approved API contract and tests are satisfied"],
      "checks": [
        {"cwd": "backend", "args": ["./mvnw", "verify"]}
      ]
    },
    {
      "id": "T-002",
      "title": "Verify all requirements",
      "owner": "Testing Agent",
      "kind": "verification",
      "requirements": ["FR-001"],
      "scope": ["backend/src/test/**", "docs/verification.md"],
      "depends_on": ["T-001"],
      "acceptance": ["All approved checks pass and traceability is verified"],
      "checks": [
        {"cwd": "backend", "args": ["./mvnw", "verify"]}
      ]
    }
  ]
}
```

For Windows, the reviewed Maven command could be
`["cmd.exe", "/d", "/c", "mvnw.cmd", "verify"]`; for npm use e.g.
`["cmd.exe", "/d", "/c", "npm.cmd", "run", "build"]`.
The developer must choose checks matching real generated files and commands.
Split checks, e.g. npm ci then npm run test:ci then npm run build, into
separate entries. Do not use interactive/watch commands as quality gates.
Do not configure destructive, secret-bearing or cloud commands as checks.

## CLI reference and recovery

From the repository root:

| Command | Purpose |
|---|---|
| python scripts/workflow.py validate | Validate IDs, owners, dependencies, checks and final task |
| python scripts/workflow.py approve | Human creates checkpoint and hashes approved files |
| python scripts/workflow.py status | Show ready, running, completed, failed and exhausted tasks |
| python scripts/workflow.py start T-001 | Require dependencies; record attempt |
| python scripts/workflow.py complete T-001 --evidence "Reviewed diff; acceptance verified" | Run every task check; store results, mark complete only on success |
| python scripts/workflow.py fail T-001 --reason "Actual blocker" | Record interrupted or failed attempt without pretending it passed |

The maximum is three attempts total (initial + two retries). A nonzero
check or missing tool fails, and dependents remain blocked. The evidence
field is a human/agent attestation, not automatically verified; CLI
checks use command exit codes, not correctness proofs. It enforces one
running task at a time and is designed for one writer/process. It uses a
local JSON checkpoint, not a concurrent scheduler or tamper-proof store.
Do not include secrets in evidence.

If an approved plan/design must change or all attempts are exhausted:
stop, inspect existing code and git diff, preserve a copy of .ai/state.json
outside the active state path, and make a reviewed new plan. You may
retain the source and re-verify existing changes, but checkpoint history
is not migrated automatically. Only the human should move the old state
and run approve again. Task status resets; never manually mark work as
complete. This is deliberate human-controlled replanning. State is
ignored by Git, so moving to a different machine requires transferring
it securely yourself or creating a new reviewed checkpoint.

Example safe reapproval prompt (before moving state):

```text
Stop implementation. Review the current checkpoint and approved plan, explain why change is needed, preserve existing application files, and propose an amended requirements/design/plan and re-verification tasks. Do not edit approved documents or the checkpoint until I approve the amendment. Do not remove or bypass failed checks.
```

## Reference links

- Custom agents: https://code.visualstudio.com/docs/agent-customization/custom-agents
- Agent file reference: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference
- Native subagents: https://code.visualstudio.com/docs/agents/run/subagents
- Instructions: https://code.visualstudio.com/docs/agent-customization/custom-instructions
- Agent skills: https://code.visualstudio.com/docs/agents/reference/agent-skills-reference
- Legacy prompt files: https://code.visualstudio.com/docs/agent-customization/prompt-files

The framework script is unit-tested; the native Copilot behavior and actual
application must be verified in your VS Code/Copilot installation. The
template's app source, product requirements, exact stack versions,
application CI and deployment assets are intentionally not pre-generated.
