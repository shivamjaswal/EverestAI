import json
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import workflow as w


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        for file in ("requirements.md", "architecture.md"):
            (self.root / "docs" / file).write_text("Status: REVIEWED\nExample", encoding="utf-8")
        self.plan = {"version": 1, "tasks": [
            self.task("T-001", [], "Backend Agent", "implementation"),
            self.task("T-002", ["T-001"], "Testing Agent", "verification"),
        ]}
        self.save()

    def tearDown(self):
        self.temp.cleanup()

    def task(self, tid, deps, owner, kind):
        return {"id": tid, "title": tid, "owner": owner, "kind": kind,
                "depends_on": deps, "scope": ["backend/**"],
                "acceptance": ["A condition"], "requirements": ["FR-001"],
                "checks": [{"cwd": ".", "args": [sys.executable, "-c", "raise SystemExit(0)"]}]}

    def save(self):
        (self.root / "docs/plan.json").write_text(json.dumps(self.plan), encoding="utf-8")

    def test_dependency_and_success(self):
        w.approve(self.root)
        with self.assertRaises(ValueError):
            w.start(self.root, "T-002")
        w.start(self.root, "T-001")
        self.assertEqual(w.complete(self.root, "T-001", "Reviewed"), 0)
        w.start(self.root, "T-002")
        self.assertEqual(w.complete(self.root, "T-002", "Reviewed"), 0)
        _, state = w.approved(self.root)
        self.assertTrue(all(t["status"] == "complete" for t in state["tasks"].values()))

    def test_requires_approval(self):
        with self.assertRaises(ValueError):
            w.start(self.root, "T-001")

    def test_approval_hash(self):
        w.approve(self.root)
        self.plan["tasks"][0]["title"] = "Changed"
        self.save()
        with self.assertRaises(ValueError):
            w.approved(self.root)

    def test_changed_requirements_block(self):
        w.approve(self.root)
        (self.root / "docs/requirements.md").write_text("Changed", encoding="utf-8")
        with self.assertRaises(ValueError):
            w.approved(self.root)

    def test_failure_retry_cap(self):
        self.plan["tasks"][0]["checks"][0]["args"][-1] = "raise SystemExit(1)"
        self.save()
        w.approve(self.root)
        for i in range(w.MAX_ATTEMPTS):
            w.start(self.root, "T-001")
            self.assertEqual(w.complete(self.root, "T-001", "Failed check expected"), 1)
        with self.assertRaises(ValueError):
            w.start(self.root, "T-001")
        with self.assertRaises(ValueError):
            w.start(self.root, "T-002")

    def test_cycle(self):
        self.plan["tasks"][0]["depends_on"] = ["T-002"]
        self.save()
        with self.assertRaises(ValueError):
            w.load_plan(self.root)

    def test_missing_check(self):
        self.plan["tasks"][0]["checks"] = []
        self.save()
        with self.assertRaises(ValueError):
            w.load_plan(self.root)

    def test_single_writer_task(self):
        w.approve(self.root)
        w.start(self.root, "T-001")
        with self.assertRaises(ValueError):
            w.start(self.root, "T-001")
        w.fail(self.root, "T-001", "Interrupted")
        w.start(self.root, "T-001")
        self.assertEqual(w.complete(self.root, "T-001", "Recovered"), 0)

    def test_plan_cannot_be_approved_twice(self):
        w.approve(self.root)
        with self.assertRaises(ValueError):
            w.approve(self.root)

    def test_unsafe_cwd(self):
        self.plan["tasks"][0]["checks"][0]["cwd"] = "../outside"
        self.save()
        with self.assertRaises(ValueError):
            w.load_plan(self.root)

    def test_final_must_depend_on_all(self):
        self.plan["tasks"][1]["depends_on"] = []
        self.save()
        with self.assertRaises(ValueError):
            w.load_plan(self.root)

    def test_placeholder_docs_block_approval(self):
        (self.root / "docs/requirements.md").write_text("TBD", encoding="utf-8")
        with self.assertRaises(ValueError):
            w.approve(self.root)


if __name__ == "__main__":
    unittest.main()
