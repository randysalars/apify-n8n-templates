from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS_DIR = REPO_ROOT / "workflows"
STARTERS_DIR = REPO_ROOT / "starters" / "python"
AFFILIATE_SCRIPT = REPO_ROOT / "scripts" / "apply_affiliate.py"

VALID_ACTOR_API_IDS = {
    "potent_armadillo_rf6~shopify-store-intel-actor",
    "potent_armadillo_rf6~ats-jobs-intel-actor",
    "potent_armadillo_rf6~workday-smartrecruiters-ats-actor",
    "potent_armadillo_rf6~app-store-intel-actor",
    "potent_armadillo_rf6~google-play-intel-actor",
    "potent_armadillo_rf6~woocommerce-store-intel-actor",
    "potent_armadillo_rf6~hacker-news-intel-actor",
}

SECRET_PATTERNS = (
    re.compile(r"apify_api_[A-Za-z0-9]{10,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"hooks\.slack\.com/services/T[A-Z0-9]+/B[A-Z0-9]+/[A-Za-z0-9]+"),
    re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}"),
)

APIFY_ACT_URL_RE = re.compile(r"https://api\.apify\.com/v2/acts/([^/]+)")
STORE_URL_RE = re.compile(r"https://apify\.com/potent_armadillo_rf6/[a-z0-9-]+(?:\?[^\s)\"'\\<>\]}]*)?")


class TestN8nWorkflowTemplates(unittest.TestCase):
    def test_expected_workflows_present(self) -> None:
        files = sorted(WORKFLOWS_DIR.glob("*.json"))
        self.assertEqual(len(files), 5)

    def test_workflow_structure_connections_actors_and_secrets(self) -> None:
        seen_api_actors: set[str] = set()

        for path in sorted(WORKFLOWS_DIR.glob("*.json")):
            raw_text = path.read_text(encoding="utf-8")

            for pat in SECRET_PATTERNS:
                self.assertIsNone(
                    pat.search(raw_text),
                    f"Potential hardcoded secret matched {pat.pattern} in {path.name}",
                )

            data = json.loads(raw_text)
            self.assertIsInstance(data, dict, path.name)
            for key in ("name", "nodes", "connections", "active", "settings", "meta"):
                self.assertIn(key, data, f"{path.name} missing top-level key {key}")
            self.assertFalse(data["active"], f"{path.name} must have active: false")
            self.assertIsInstance(data["nodes"], list, path.name)
            self.assertGreaterEqual(len(data["nodes"]), 4, path.name)

            node_ids: set[str] = set()
            node_names: set[str] = set()
            sticky_count = 0

            for node in data["nodes"]:
                for field in ("id", "name", "type", "typeVersion", "position", "parameters"):
                    self.assertIn(field, node, f"Node in {path.name} missing {field}")
                self.assertNotIn(node["id"], node_ids, f"Duplicate node id {node['id']} in {path.name}")
                self.assertNotIn(node["name"], node_names, f"Duplicate node name {node['name']} in {path.name}")
                node_ids.add(node["id"])
                node_names.add(node["name"])

                pos = node["position"]
                self.assertIsInstance(pos, list)
                self.assertEqual(len(pos), 2)
                self.assertTrue(all(isinstance(v, (int, float)) for v in pos))

                if node["type"] == "n8n-nodes-base.stickyNote":
                    sticky_count += 1

                if node["type"] == "n8n-nodes-base.httpRequest":
                    url = node["parameters"].get("url", "")
                    match = APIFY_ACT_URL_RE.search(url)
                    self.assertIsNotNone(match, f"Unexpected HTTP URL in {path.name}: {url}")
                    actor_id = match.group(1)
                    self.assertIn(actor_id, VALID_ACTOR_API_IDS, f"Invalid actor slug {actor_id}")
                    self.assertIn("/run-sync-get-dataset-items", url)
                    seen_api_actors.add(actor_id)

            self.assertGreaterEqual(sticky_count, 1, f"{path.name} needs at least one stickyNote")

            connections = data["connections"]
            self.assertIsInstance(connections, dict)
            for src_name, branches in connections.items():
                self.assertIn(src_name, node_names, f"Connection source {src_name} missing in {path.name}")
                for branch_groups in branches.values():
                    for group in branch_groups:
                        for conn in group:
                            self.assertIn(
                                conn["node"],
                                node_names,
                                f"Connection target {conn['node']} missing in {path.name}",
                            )

        self.assertEqual(seen_api_actors, VALID_ACTOR_API_IDS)


class TestAffiliateScript(unittest.TestCase):
    def test_apply_affiliate_idempotent_and_valid_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_root = Path(tmpdir)
            shutil.copy2(REPO_ROOT / "README.md", tmp_root / "README.md")
            shutil.copytree(REPO_ROOT / "workflows", tmp_root / "workflows")
            shutil.copytree(REPO_ROOT / "starters", tmp_root / "starters")
            shutil.copytree(REPO_ROOT / "docs", tmp_root / "docs")

            # 1. Apply partnerA
            res1 = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--code", "partnerA", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res1.returncode, 0, res1.stderr)

            # 2. Verify check passes for partnerA and fails for partnerB
            chk_ok = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--code", "partnerA", "--check", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(chk_ok.returncode, 0, chk_ok.stdout + chk_ok.stderr)

            chk_fail = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--code", "partnerB", "--check", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(chk_fail.returncode, 1)

            # 3. Update to partnerB and re-run to confirm idempotency
            res2 = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--code", "partnerB", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res2.returncode, 0, res2.stderr)

            res3 = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--code", "partnerB", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res3.returncode, 0, res3.stderr)
            self.assertIn("No changes needed", res3.stdout)

            for wf in (tmp_root / "workflows").glob("*.json"):
                parsed = json.loads(wf.read_text(encoding="utf-8"))
                self.assertIn("nodes", parsed)

            readme_text = (tmp_root / "README.md").read_text(encoding="utf-8")
            urls = STORE_URL_RE.findall(readme_text)
            self.assertGreater(len(urls), 0)
            for u in urls:
                self.assertIn("fpr=partnerB", u)
                self.assertEqual(u.count("fpr="), 1)
                self.assertNotIn("partnerA", u)

            # 4. Remove cleanly
            res_rm = subprocess.run(
                [sys.executable, str(AFFILIATE_SCRIPT), "--remove", "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res_rm.returncode, 0, res_rm.stderr)
            for check_path in [
                tmp_root / "README.md",
                *(tmp_root / "workflows").glob("*.json"),
                *(tmp_root / "starters" / "python").glob("*.py"),
                *(tmp_root / "docs").rglob("*.md"),
            ]:
                for u in STORE_URL_RE.findall(check_path.read_text(encoding="utf-8")):
                    self.assertNotIn("fpr=", u, f"Found leftover fpr= in {u} ({check_path.name})")


class TestPythonStartersDryRun(unittest.TestCase):
    def _run_dry(self, script_name: str) -> dict:
        env = {k: v for k, v in os.environ.items() if k != "APIFY_TOKEN"}
        res = subprocess.run(
            [sys.executable, str(STARTERS_DIR / script_name), "--dry-run"],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, f"{script_name} failed: {res.stderr}")
        payload = json.loads(res.stdout)
        self.assertTrue(payload.get("dryRun"))
        return payload

    def test_shopify_starter_dry_run(self) -> None:
        data = self._run_dry("enrich_shopify_leads.py")
        self.assertIn("potent_armadillo_rf6~shopify-store-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["onlyShopify"])

    def test_ats_starter_dry_run(self) -> None:
        data = self._run_dry("track_competitor_hiring.py")
        actors = {c["actor"] for c in data["calls"]}
        self.assertEqual(
            actors,
            {
                "potent_armadillo_rf6~ats-jobs-intel-actor",
                "potent_armadillo_rf6~workday-smartrecruiters-ats-actor",
            },
        )

    def test_reviews_starter_dry_run(self) -> None:
        data = self._run_dry("mine_app_review_painpoints.py")
        actors = {c["actor"] for c in data["calls"]}
        self.assertEqual(
            actors,
            {
                "potent_armadillo_rf6~app-store-intel-actor",
                "potent_armadillo_rf6~google-play-intel-actor",
            },
        )
        for c in data["calls"]:
            self.assertTrue(c["payload"]["reviewsOnly"])
            self.assertEqual(c["payload"]["maxRating"], 2)

    def test_woocommerce_starter_dry_run(self) -> None:
        data = self._run_dry("woocommerce_store_leads.py")
        self.assertIn("potent_armadillo_rf6~woocommerce-store-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["onlyWooCommerce"])

    def test_hacker_news_starter_dry_run(self) -> None:
        data = self._run_dry("hacker_news_hiring_radar.py")
        self.assertIn("potent_armadillo_rf6~hacker-news-intel-actor", data["endpoint"])
        self.assertEqual(data["payload"]["mode"], "whoIsHiring")
        self.assertTrue(data["payload"]["remoteOnly"])
        self.assertEqual(data["payload"]["maxItems"], 50)

    def test_hacker_news_real_schema_python_and_js(self) -> None:
        sample_row = {
            "recordType": "hiring_lead",
            "objectID": "42999999",
            "hnUrl": "https://news.ycombinator.com/item?id=42999999",
            "author": "founder_handle",
            "createdAt": "2026-12-01T16:00:00.000Z",
            "title": "Ask HN: Who is hiring? (December 2026)",
            "headerLine": "Acme AI | Senior Python & TypeScript Engineer | REMOTE (US/EU) | $180k-$220k",
            "company": "Acme AI",
            "isRemote": True,
            "locations": ["Remote", "US", "EU"],
            "salaryText": "$180k-$220k",
            "applyUrls": ["https://acme.ai/careers/senior-eng"],
            "contactEmails": ["jobs@acme.ai"],
            "techKeywords": ["Python", "TypeScript", "Postgres"],
            "text": "Acme AI | Senior Python & TypeScript Engineer | REMOTE (US/EU) | $180k-$220k\nBuilding distributed data pipelines.",
        }

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import hacker_news_hiring_radar as hn_mod
        finally:
            sys.path.pop(0)

        py_rows = hn_mod.normalize_hiring_rows(
            [sample_row],
            keywords=["Python", "TypeScript", "Rust"],
            require_salary=True,
        )
        self.assertEqual(len(py_rows), 1)
        self.assertEqual(py_rows[0]["objectID"], "42999999")
        self.assertEqual(py_rows[0]["dedupeKey"], "hn:42999999")
        self.assertEqual(py_rows[0]["role"], sample_row["headerLine"])
        self.assertNotIn("Ask HN: Who is hiring?", py_rows[0]["role"])
        self.assertEqual(py_rows[0]["location"], "Remote, US, EU")
        self.assertEqual(py_rows[0]["applyUrl"], "https://acme.ai/careers/senior-eng")
        self.assertEqual(py_rows[0]["contactEmails"], "jobs@acme.ai")
        self.assertEqual(py_rows[0]["matchedKeywords"], "Python, TypeScript")

        node_bin = shutil.which("node")
        if node_bin:
            wf = json.loads((WORKFLOWS_DIR / "05-hacker-news-whos-hiring-radar.json").read_text(encoding="utf-8"))
            filter_node = next(n for n in wf["nodes"] if n["id"] == "wf05-code-filter")
            js_code = filter_node["parameters"]["jsCode"]
            harness = (
                "const sample = " + json.dumps([{"json": sample_row}]) + ";\n"
                "const $ = () => ({ first: () => ({ json: { techKeywords: ['Python', 'TypeScript', 'Rust'], requireSalary: true } }) });\n"
                "const $input = { all: () => sample };\n"
                "const fn = new Function('$', '$input', " + json.dumps(js_code) + ");\n"
                "console.log(JSON.stringify(fn($, $input)));\n"
            )
            res = subprocess.run([node_bin, "-e", harness], capture_output=True, text=True, check=False)
            self.assertEqual(res.returncode, 0, res.stderr)
            js_out = json.loads(res.stdout)
            self.assertEqual(len(js_out), 1)
            j = js_out[0]["json"]
            self.assertEqual(j["objectID"], "42999999")
            self.assertEqual(j["dedupeKey"], "hn:42999999")
            self.assertEqual(j["role"], sample_row["headerLine"])
            self.assertEqual(j["location"], "Remote, US, EU")
            self.assertEqual(j["applyUrl"], "https://acme.ai/careers/senior-eng")
            self.assertEqual(j["contactEmails"], "jobs@acme.ai")
            self.assertEqual(j["matchedKeywords"], "Python, TypeScript")


if __name__ == "__main__":
    unittest.main()
