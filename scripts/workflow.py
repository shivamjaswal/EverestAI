"""Local, single-writer task coordinator; Python 3.10+, standard library only."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_ATTEMPTS = 3
OWNERS = {
    "Architect Agent", "Database Agent", "Backend Agent", "Frontend Agent",
    "Testing Agent", "Reviewer Agent", "DevOps Agent",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def safe_cwd(root, value):
    require(nonempty(value), "Check cwd must be a nonempty relative path")
    p = Path(value)
    require(not p.is_absolute() and ".." not in p.parts, f"Unsafe cwd: {value}")
    resolved = (root / p).resolve()
    require(resolved.is_relative_to(root.resolve()), f"cwd escapes repository: {value}")
    return resolved


def load_plan(root):
    raw = (root / "docs/plan.json").read_bytes()
    plan = json.loads(raw)
    require(isinstance(plan, dict) and plan.get("version") == 1,
            "Expected a plan object with version 1")
    tasks = plan.get("tasks")
    require(isinstance(tasks, list) and tasks, "Plan has no tasks; finish design first")
    by_id = {}
    for task in tasks:
        require(isinstance(task, dict), "Each task must be an object")
        tid = task.get("id")
        require(isinstance(tid, str) and re.fullmatch(r"[A-Z][A-Z0-9-]{0,31}", tid),
                f"Invalid task ID: {tid}")
        require(tid not in by_id, f"Duplicate task ID: {tid}")
        require(nonempty(task.get("title")), f"{tid}: title required")
        require(task.get("owner") in OWNERS, f"{tid}: invalid owner")
        for key in ("scope", "acceptance", "requirements"):
            arr = task.get(key)
            require(isinstance(arr, list) and arr and all(nonempty(x) for x in arr),
                    f"{tid}: {key} must be a nonempty string array")
        deps = task.get("depends_on")
        require(isinstance(deps, list) and all(nonempty(d) for d in deps),
                f"{tid}: depends_on must be an array of IDs")
        require(len(deps) == len(set(deps)) and tid not in deps, f"{tid}: invalid dependencies")
        checks = task.get("checks")
        require(isinstance(checks, list), f"{tid}: checks must be an array")
        require(task.get("kind") in ("implementation", "documentation", "verification"),
                f"{tid}: invalid kind")
        require(task["kind"] == "documentation" or checks,
                f"{tid}: implementation and verification require executable checks")
        for c in checks:
            require(isinstance(c, dict), f"{tid}: check must be an object")
            safe_cwd(root, c.get("cwd"))
            args = c.get("args")
            require(isinstance(args, list) and args and all(nonempty(a) for a in args),
                    f"{tid}: check args must be a nonempty string array")
        by_id[tid] = task
    for tid, task in by_id.items():
        require(all(d in by_id for d in task["depends_on"]), f"{tid}: unknown dependency")

    def ancestors(tid, path):
        require(tid not in path, f"Dependency cycle involving {tid}")
        out = set()
        for dep in by_id[tid]["depends_on"]:
            out.add(dep)
            out.update(ancestors(dep, path | {tid}))
        return out

    for tid in by_id:
        ancestors(tid, set())
    finals = [t for t in tasks if t["kind"] == "verification"]
    require(len(finals) == 1, "Plan must contain exactly one final verification task")
    final = finals[0]
    require(final["owner"] == "Testing Agent", "Final verification must belong to Testing Agent")
    require(ancestors(final["id"], set()) == set(by_id) - {final["id"]},
            "Final verification must depend transitively on every other task")
    return by_id, hashlib.sha256(raw).hexdigest()


def design_hashes(root):
    return {name: hashlib.sha256((root / "docs" / name).read_bytes()).hexdigest()
            for name in ("requirements.md", "architecture.md")}


def state_path(root):
    return root / ".ai/state.json"


def write_state(root, state):
    path = state_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def approved(root):
    plan, digest = load_plan(root)
    path = state_path(root)
    require(path.exists(), "No approved checkpoint. The human must run approve first.")
    state = json.loads(path.read_text(encoding="utf-8"))
    require(state.get("plan_sha256") == digest, "Approved plan changed. Stop for human review.")
    require(state.get("design_sha256") == design_hashes(root),
            "Approved requirements/design changed. Stop for human review.")
    require(set(state["tasks"]) == set(plan), "Checkpoint task IDs do not match plan")
    return plan, state


def approve(root):
    plan, digest = load_plan(root)
    require(not state_path(root).exists(), "Existing state found. Do not overwrite it.")
    for name in ("requirements.md", "architecture.md"):
        content = (root / "docs" / name).read_text(encoding="utf-8")
        require(content.strip() and "TBD" not in content and "Status: DRAFT" not in content,
                f"Finish reviewing docs/{name} before approving")
    state = {
        "plan_sha256": digest, "design_sha256": design_hashes(root), "approved_at": now(),
        "tasks": {tid: {"status": "pending", "attempts": 0, "history": []} for tid in plan},
    }
    write_state(root, state)
    print("Approved plan checkpoint created. Approval records user intent, not a security boundary.")


def ready(plan, state, tid):
    task = state["tasks"][tid]
    return (task["status"] in ("pending", "failed") and task["attempts"] < MAX_ATTEMPTS
            and all(state["tasks"][d]["status"] == "complete" for d in plan[tid]["depends_on"]))


def status(root):
    plan, state = approved(root)
    for tid, task in state["tasks"].items():
        label = "ready" if ready(plan, state, tid) else task["status"]
        if task["status"] == "failed" and task["attempts"] >= MAX_ATTEMPTS:
            label = "retry-exhausted"
        print(f'{tid:20s} {label:16s} attempts={task["attempts"]}/{MAX_ATTEMPTS}  {plan[tid]["title"]}')
    completed = sum(t["status"] == "complete" for t in state["tasks"].values())
    print(f"Complete: {completed}/{len(plan)}. Checkpoint: .ai/state.json")


def get_task(root, tid):
    plan, state = approved(root)
    require(tid in plan, f"Unknown task {tid}")
    return plan, state, state["tasks"][tid]


def start(root, tid):
    plan, state, task = get_task(root, tid)
    require(not any(t["status"] == "running" for t in state["tasks"].values()),
            "Another task is running; resolve it before starting a new task.")
    require(ready(plan, state, tid), f"{tid} is not ready (dependencies, status or retry limit)")
    task["attempts"] += 1
    task["status"] = "running"
    task["history"].append({"event": "start", "attempt": task["attempts"], "at": now()})
    write_state(root, state)
    print(f"Started {tid}, attempt {task['attempts']}/{MAX_ATTEMPTS}")


def fail(root, tid, reason):
    require(nonempty(reason), "A factual failure reason is required")
    _, state, task = get_task(root, tid)
    require(task["status"] == "running", f"{tid} is not running")
    task["status"] = "failed"
    task["history"].append({"event": "fail", "at": now(), "reason": reason})
    write_state(root, state)
    print(f"Recorded failed attempt for {tid}")


def complete(root, tid, evidence):
    require(nonempty(evidence), "Provide factual acceptance/review evidence")
    plan, state, task = get_task(root, tid)
    require(task["status"] == "running", f"{tid} is not running")
    results = []
    for check in plan[tid]["checks"]:
        args = check["args"]
        cwd = safe_cwd(root, check["cwd"])
        print(f"Checking {tid}: {args!r} in {cwd}", flush=True)
        try:
            result = subprocess.run(args, cwd=cwd, shell=False, timeout=600, check=False)
            code = result.returncode
            reason = "" if code == 0 else f"exit {code}"
        except (OSError, subprocess.TimeoutExpired) as exc:
            code, reason = None, f"{type(exc).__name__}: {exc}"
        results.append({"cwd": check["cwd"], "args": args, "returncode": code, "error": reason})
        if code != 0:
            task["status"] = "failed"
            task["history"].append({"event": "check-fail", "at": now(),
                                    "evidence": evidence, "checks": results})
            write_state(root, state)
            print(f"{tid} failed: {reason}", file=sys.stderr)
            return 1
    task["status"] = "complete"
    task["history"].append({"event": "complete", "at": now(), "evidence": evidence,
                            "checks": results, "manual_only": not bool(results)})
    write_state(root, state)
    print(f"{tid} complete ({'approved checks passed' if results else 'manual evidence only'})")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="command", required=True)
    for cmd in ("validate", "approve", "status"):
        subs.add_parser(cmd)
    for cmd in ("start", "fail", "complete"):
        sub = subs.add_parser(cmd)
        sub.add_argument("task")
        if cmd == "fail":
            sub.add_argument("--reason", required=True)
        if cmd == "complete":
            sub.add_argument("--evidence", required=True)
    args = p.parse_args()
    try:
        if args.command == "validate":
            plan, digest = load_plan(ROOT)
            print(f"Valid plan: {len(plan)} tasks; SHA-256 {digest}")
        elif args.command == "approve":
            approve(ROOT)
        elif args.command == "status":
            status(ROOT)
        elif args.command == "start":
            start(ROOT, args.task)
        elif args.command == "fail":
            fail(ROOT, args.task, args.reason)
        elif args.command == "complete":
            return complete(ROOT, args.task, args.evidence)
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"Workflow blocked: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
