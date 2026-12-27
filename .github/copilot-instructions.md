# Repository-wide engineering policy

This repository is a reusable application-development template. Read
`docs/requirements.md`, `docs/architecture.md`, `docs/plan.json`, and relevant
scoped instructions before implementation. Empty documents are templates,
not approved specifications.

- Default stack (confirm during design): Java 21 + supported compatible Spring
  Boot release + Maven, React + TypeScript + Vite, MySQL, Flyway, Spring Security,
  JUnit/Mockito, Vitest, Docker, Kubernetes and GitHub Actions. Prefer a modular
  monolith unless requirements justify microservices. Pin compatible versions
  and record choices in the architecture; do not assume latest.
- Requirements and acceptance criteria are authoritative. Ask about material
  ambiguity; never invent a business rule, fake test result or claim unrun work.
- Implement the smallest useful vertical slices. Use SOLID where it helps,
  explicit types, sensible names, constructor injection, input validation,
  consistent errors, and minimal dependencies. Do not overengineer.
- Keep secrets out of source/logs/test fixtures. Use environment variables,
  least privilege, validated authorization, safe SQL, safe error messages,
  and approved dependency versions. Never disable security to pass a test.
- Inspect existing files and git diff before changing them. Preserve user edits.
  Do not overwrite unrelated files, commit, push, publish, provision, or spend
  money without explicit user approval. Never run destructive commands silently.
- Use real commands and record exit codes. Never remove meaningful tests,
  skip them, or weaken checks simply to make a gate green.
- The Master Agent coordinates; workers receive explicit task scope, approved
  requirements, contracts, and acceptance criteria. Workers must not modify
  the workflow state, approval records, or another worker's scope.
- Before coding, obtain requirements and design approval. The human runs the
  plan-approval CLI. Follow .github/skills/orchestrate-development/SKILL.md.
- If a project differs from the default stack, update its scoped instructions
  and checks after design approval. These defaults are not business rules.
