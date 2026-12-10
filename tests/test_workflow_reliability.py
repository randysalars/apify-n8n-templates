from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from audit_workflow_reliability import audit_repo  # noqa: E402


class TestWorkflowReliabilityAudit(unittest.TestCase):
    def test_live_repo_passes_reliability_audit(self) -> None:
        report = audit_repo(REPO_ROOT)
        self.assertEqual(report["critical_issues"], [])
        self.assertEqual(report["summary"]["status"], "pass")
        self.assertEqual(report["summary"]["workflow_count"], 13)
        self.assertEqual(report["summary"]["starter_count"], 13)
        self.assertEqual(report["summary"]["starters_supporting_dry_run"], 13)
        self.assertEqual(report["summary"]["starters_stdlib_only"], 13)
        self.assertEqual(report["summary"]["workflows_with_sticky_docs"], 13)

    def test_catches_broken_workflow_node_references(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            wf_dir = root / "workflows"
            wf_dir.mkdir(parents=True)

            bad_wf = {
                "name": "Broken Connection Workflow",
                "nodes": [
                    {
                        "id": "n1",
                        "name": "Start Trigger",
                        "type": "n8n-nodes-base.manualTrigger",
                        "typeVersion": 1,
                        "position": [0, 0],
                        "parameters": {},
                    }
                ],
                "connections": {
                    "Start Trigger": {
                        "main": [[{"node": "Ghost Target Node", "type": "main", "index": 0}]]
                    },
                    "Ghost Source Node": {
                        "main": [[{"node": "Start Trigger", "type": "main", "index": 0}]]
                    },
                },
            }
            (wf_dir / "broken.json").write_text(json.dumps(bad_wf), encoding="utf-8")

            report = audit_repo(root)
            codes = {issue["code"] for issue in report["critical_issues"]}
            self.assertIn("missing_connection_target", codes)
            self.assertIn("missing_connection_source", codes)

    def test_catches_starter_missing_dry_run_and_non_stdlib_import(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            starters_dir = root / "starters" / "python"
            starters_dir.mkdir(parents=True)

            (starters_dir / "bad_starter.py").write_text(
                "import json\nimport requests\n\ndef main():\n    print(json.dumps({'ok': True}))\n",
                encoding="utf-8",
            )

            report = audit_repo(root)
            codes = {issue["code"] for issue in report["critical_issues"]}
            self.assertIn("missing_dry_run", codes)
            self.assertIn("non_stdlib_import", codes)

    def test_catches_hardcoded_secret_patterns(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            wf_dir = root / "workflows"
            starters_dir = root / "starters" / "python"
            wf_dir.mkdir(parents=True)
            starters_dir.mkdir(parents=True)

            wf_payload = {
                "name": "Leaky Workflow",
                "nodes": [
                    {
                        "id": "n1",
                        "name": "Manual Trigger",
                        "type": "n8n-nodes-base.manualTrigger",
                        "typeVersion": 1,
                        "position": [0, 0],
                        "parameters": {},
                    },
                    {
                        "id": "n2",
                        "name": "Slack Alert",
                        "type": "n8n-nodes-base.httpRequest",
                        "typeVersion": 4,
                        "position": [200, 0],
                        "parameters": {
                            "url": "https://hooks.slack.com/services/T00000001/B00000002/abcdefghijklmnop1234",
                            "bearer": "Bearer abcdefghijklmnopqrstuvwxyz123456",
                        },
                    },
                ],
                "connections": {
                    "Manual Trigger": {
                        "main": [[{"node": "Slack Alert", "type": "main", "index": 0}]]
                    }
                },
            }
            (wf_dir / "leaky.json").write_text(json.dumps(wf_payload), encoding="utf-8")

            (starters_dir / "leaky_starter.py").write_text(
                'import argparse\nTOKEN = "apify_api_secretTokenValue12345"\nSLACK = "xoxb-1234567890-secretvalue"\n'
                'def parse():\n    p = argparse.ArgumentParser()\n    p.add_argument("--dry-run")\n',
                encoding="utf-8",
            )

            report = audit_repo(root)
            secret_issues = [i for i in report["critical_issues"] if i["code"] == "hardcoded_secret"]
            self.assertGreaterEqual(len(secret_issues), 4)

            strict_run = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "audit_workflow_reliability.py"),
                    "--repo-root",
                    str(root),
                    "--format",
                    "json",
                    "--strict",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(strict_run.returncode, 1)
            parsed = json.loads(strict_run.stdout)
            self.assertEqual(parsed["summary"]["status"], "fail")


if __name__ == "__main__":
    unittest.main()
