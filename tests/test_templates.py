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

LIVE_STORE_SLUGS = {
    "ecommerce-store-checker",
    "career-site-jobs-scraper",
    "app-store-intel-actor",
    "google-play-intel-actor",
    "bluesky-social-intel-actor",
    "apple-podcasts-intel-actor",
    "yc-companies-scraper",
    "federal-contracts-expiring-awards",
}

VALID_ACTOR_API_IDS = {f"potent_armadillo_rf6~{slug}" for slug in LIVE_STORE_SLUGS}

PENDING_STORE_SLUGS: set[str] = set()

# Names that stopped existing on December 26, 2026: renamed or merged Actors
# (old name -> current name) and Actors that are being unpublished.
RENAMED_ACTOR_SLUGS = {
    "ats-jobs-intel-actor": "career-site-jobs-scraper",
    "workday-smartrecruiters-ats-actor": "career-site-jobs-scraper",
    "shopify-store-intel-actor": "ecommerce-store-checker",
    "woocommerce-store-intel-actor": "ecommerce-store-checker",
    "usaspending-contracts-intel-actor": "federal-contracts-expiring-awards",
    "yc-companies-intel-actor": "yc-companies-scraper",
}

RETIRED_ACTOR_SLUGS = {
    "hacker-news-intel-actor",
    "github-repo-intel-actor",
    "sec-form-d-intel-actor",
    "sec-8k-filings-intel-actor",
    "steam-games-intel-actor",
    "package-registry-intel-actor",
    "clinicaltrials-intel-actor",
    "federal-register-intel-actor",
    "openfda-recalls-intel-actor",
    "wp-plugins-intel-actor",
}

# Input and output fields of the old Actors that the current Actors do not have.
REMOVED_ACTOR_FIELDS = (
    "onlyShopify",
    "onlyWooCommerce",
    "checkProductsJson",
    "checkWpJson",
    "checkStoreApiProducts",
    "installedPlugins",
    "estimatedCategoryCount",
    "workdayUrls",
    "smartrecruitersCompanies",
    "includeDetails",
)

RETIRED_DIR = REPO_ROOT / "retired"
RETIRED_WORKFLOWS = {
    "05-hacker-news-whos-hiring-radar.json",
    "08-steam-deals-player-count-tracker.json",
    "09-sec-form-d-funded-startups-crm-n8n.json",
    "10-github-rising-repos-maintainer-leads-n8n.json",
    "13-npm-pypi-package-adoption-leads.json",
}
RETIRED_STARTERS = {
    "hacker_news_hiring_radar.py",
    "steam_deals_tracker.py",
    "sec_form_d_funding_radar.py",
    "github_rising_repos_leads.py",
    "package_adoption_leads.py",
}

EXPECTED_STARTERS = {
    "enrich_shopify_leads.py",
    "track_competitor_hiring.py",
    "mine_app_review_painpoints.py",
    "woocommerce_store_leads.py",
    "bluesky_social_monitor.py",
    "apple_podcasts_outreach.py",
    "yc_startups_leads.py",
    "usaspending_govcon_radar.py",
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
    def test_expected_workflows_and_starters_present(self) -> None:
        wf_files = sorted(WORKFLOWS_DIR.glob("*.json"))
        self.assertEqual(len(wf_files), 8)
        starter_files = {p.name for p in STARTERS_DIR.glob("*.py")}
        self.assertEqual(starter_files, EXPECTED_STARTERS)

    def test_workflow_structure_connections_actors_and_secrets(self) -> None:
        seen_api_actors: set[str] = set()
        node_bin = shutil.which("node")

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
                    if "api.apify.com" in url:
                        match = APIFY_ACT_URL_RE.search(url)
                        self.assertIsNotNone(match, f"Unexpected Apify HTTP URL in {path.name}: {url}")
                        actor_id = match.group(1)
                        self.assertIn(actor_id, VALID_ACTOR_API_IDS, f"Invalid actor slug {actor_id}")
                        self.assertIn("/run-sync-get-dataset-items", url)
                        seen_api_actors.add(actor_id)
                    else:
                        self.assertIn(
                            "$env.",
                            url,
                            f"Webhook httpRequest URL in {path.name}:{node['id']} must use $env placeholder: {url}",
                        )

                if node["type"] == "n8n-nodes-base.code" and node_bin:
                    js_code = node["parameters"].get("jsCode", "")
                    self.assertTrue(js_code.strip(), f"Empty jsCode in {path.name}:{node['id']}")
                    syntax_check = f"new Function('$', '$input', {json.dumps(js_code)});"
                    res = subprocess.run(
                        [node_bin, "-e", syntax_check],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    self.assertEqual(
                        res.returncode,
                        0,
                        f"JS syntax error in {path.name}:{node['id']}: {res.stderr}",
                    )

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

    def test_readme_and_directory_submissions_cross_links(self) -> None:
        readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        for expected in (
            "https://github.com/randysalars/signal-feeds-mcp",
            "https://signal-feeds-hub.randy-232.workers.dev",
            "https://signal-feeds-hub.randy-232.workers.dev/mcp",
            "/llms.txt",
            "docs/directory-submissions.md",
            "APIFY_TOKEN",
            "APIFY_API_TOKEN",
            "SIGNAL_FEEDS_API_KEY",
            "all 8 workflows",
            "8 fast, browserless, Pay-Per-Event Apify Actors",
            "ecommerce-store-checker",
            "career-site-jobs-scraper",
            "yc-companies-scraper",
            "federal-contracts-expiring-awards",
            "retired/README.md",
            "$0.002 per store checked",
            "$0.002 per job delivered",
            "$0.004 per award delivered",
            "$0.001 per company delivered",
            "$0.00005 per run start",
        ):
            self.assertIn(expected, readme_text)

        submissions_path = REPO_ROOT / "docs" / "directory-submissions.md"
        self.assertTrue(submissions_path.is_file())
        submissions_text = submissions_path.read_text(encoding="utf-8")

        for pat in SECRET_PATTERNS:
            self.assertIsNone(
                pat.search(submissions_text),
                f"Potential hardcoded secret matched {pat.pattern} in directory-submissions.md",
            )

        for expected in (
            "https://github.com/randysalars/signal-feeds-mcp",
            "https://signal-feeds-hub.randy-232.workers.dev/mcp",
            "https://signal-feeds-hub.randy-232.workers.dev/openapi.json",
            "APIFY_API_TOKEN",
            "SIGNAL_FEEDS_API_KEY",
            "ecommerce-store-checker",
            "career-site-jobs-scraper",
            "yc-companies-scraper",
            "federal-contracts-expiring-awards",
            "8 live Apify Store Actors",
            "December 26, 2026",
            "smithery.ai",
            "mcp.so",
            "glama.ai",
            "awesome-mcp-servers",
            "Show HN",
            "r/n8n",
            "r/webscraping",
        ):
            self.assertIn(expected, submissions_text)

        listings_text = (REPO_ROOT / "docs" / "n8n-community-listings.md").read_text(encoding="utf-8")
        for expected in (
            "8 workflows",
            "8 Apify Actors",
            "ecommerce-store-checker",
            "career-site-jobs-scraper",
            "yc-companies-scraper",
            "federal-contracts-expiring-awards",
        ):
            self.assertIn(expected, listings_text)

        expected_live_urls = {
            f"https://apify.com/potent_armadillo_rf6/{slug}?fpr=wn3iw2"
            for slug in LIVE_STORE_SLUGS
        }
        found_store_urls = set(STORE_URL_RE.findall(submissions_text))
        self.assertEqual(found_store_urls, expected_live_urls)

    def test_no_pending_actor_store_urls(self) -> None:
        self.assertEqual(len(LIVE_STORE_SLUGS), 8)
        self.assertEqual(len(PENDING_STORE_SLUGS), 0)
        target_files = [
            REPO_ROOT / "README.md",
            *sorted(WORKFLOWS_DIR.glob("*.json")),
            *sorted(STARTERS_DIR.glob("*.py")),
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
        ]
        self.assertGreaterEqual(len(target_files), 23)
        slug_re = re.compile(r"https://apify\.com/potent_armadillo_rf6/([a-z0-9-]+)")
        for path in target_files:
            content = path.read_text(encoding="utf-8")
            for pending_slug in PENDING_STORE_SLUGS:
                self.assertNotIn(
                    f"https://apify.com/potent_armadillo_rf6/{pending_slug}",
                    content,
                    f"Pending Actor Store URL found in {path.relative_to(REPO_ROOT)}: {pending_slug}",
                )
            for url in STORE_URL_RE.findall(content):
                for pending_slug in PENDING_STORE_SLUGS:
                    self.assertNotIn(
                        pending_slug,
                        url,
                        f"Pending Actor Store URL found in {path.relative_to(REPO_ROOT)}: {url}",
                    )
                m = slug_re.match(url)
                self.assertIsNotNone(m, f"Unexpected Store URL format in {path.relative_to(REPO_ROOT)}: {url}")
                self.assertIn(
                    m.group(1),
                    LIVE_STORE_SLUGS,
                    f"Non-live Actor Store URL found in {path.relative_to(REPO_ROOT)}: {url}",
                )


class TestRenamedAndRetiredActors(unittest.TestCase):
    """Nothing that looks usable may point at an Actor name that no longer exists."""

    def _active_files(self) -> list[Path]:
        return [
            *sorted(WORKFLOWS_DIR.glob("*.json")),
            *sorted(STARTERS_DIR.glob("*.py")),
        ]

    def _doc_files(self) -> list[Path]:
        return [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").rglob("*.md"))]

    def test_active_workflows_and_starters_use_no_old_names_or_fields(self) -> None:
        gone = set(RENAMED_ACTOR_SLUGS) | RETIRED_ACTOR_SLUGS
        for path in self._active_files():
            content = path.read_text(encoding="utf-8")
            rel = path.relative_to(REPO_ROOT)
            for slug in gone:
                self.assertNotIn(slug, content, f"{rel} still names {slug}")
            for field in REMOVED_ACTOR_FIELDS:
                self.assertIsNone(
                    re.search(rf"\b{field}\b", content),
                    f"{rel} still uses the removed field {field}",
                )
            for actor_id in re.findall(r"potent_armadillo_rf6~[a-z0-9-]+", content):
                self.assertIn(actor_id, VALID_ACTOR_API_IDS, f"{rel} calls unknown Actor {actor_id}")

    def test_docs_never_link_or_call_an_old_name(self) -> None:
        gone = set(RENAMED_ACTOR_SLUGS) | RETIRED_ACTOR_SLUGS
        for path in self._doc_files():
            content = path.read_text(encoding="utf-8")
            rel = path.relative_to(REPO_ROOT)
            for slug in gone:
                self.assertNotIn(f"potent_armadillo_rf6/{slug}", content, f"{rel} links to {slug}")
                self.assertNotIn(f"potent_armadillo_rf6~{slug}", content, f"{rel} calls {slug}")
            for retired_file in RETIRED_WORKFLOWS:
                self.assertNotIn(f"(workflows/{retired_file})", content, rel)
                self.assertNotIn(f"../../workflows/{retired_file}", content, rel)
            for retired_file in RETIRED_STARTERS:
                self.assertNotIn(f"python3 starters/python/{retired_file}", content, rel)
                self.assertNotIn(f"(starters/python/{retired_file})", content, rel)
            # Old prices of the reworked Actors must not come back.
            for old_price in ("store-enriched", "contact-page-deep-scan", "job-scraped", "$5.00/1K"):
                self.assertNotIn(old_price, content, f"{rel} states an old price ({old_price})")

    def test_readme_explains_every_rename_and_retirement(self) -> None:
        readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## Renamed and Retired Actors", readme_text)
        for old_slug, new_slug in RENAMED_ACTOR_SLUGS.items():
            row = next(
                (line for line in readme_text.splitlines() if line.startswith(f"| `{old_slug}` |")),
                None,
            )
            self.assertIsNotNone(row, f"README has no rename row for {old_slug}")
            self.assertIn(f"`{new_slug}`", row)
        for slug in RETIRED_ACTOR_SLUGS:
            self.assertIn(f"`{slug}`", readme_text)

    def test_retired_folder_is_clearly_marked(self) -> None:
        retired_readme = RETIRED_DIR / "README.md"
        self.assertTrue(retired_readme.is_file())
        readme_text = retired_readme.read_text(encoding="utf-8")
        self.assertIn("retired", readme_text.lower())

        wf_dir = RETIRED_DIR / "workflows"
        self.assertEqual({p.name for p in wf_dir.glob("*.json")}, RETIRED_WORKFLOWS)
        for path in sorted(wf_dir.glob("*.json")):
            self.assertIn(path.name, readme_text)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertTrue(data["name"].startswith("[RETIRED] "), path.name)
            self.assertFalse(data["active"], path.name)
            first_note = next(n for n in data["nodes"] if n["type"] == "n8n-nodes-base.stickyNote")
            self.assertTrue(first_note["parameters"]["content"].startswith("**RETIRED"), path.name)
            self.assertFalse((WORKFLOWS_DIR / path.name).exists(), f"{path.name} is also in workflows/")

        st_dir = RETIRED_DIR / "starters" / "python"
        self.assertEqual({p.name for p in st_dir.glob("*.py")}, RETIRED_STARTERS)
        env = {k: v for k, v in os.environ.items() if k != "APIFY_TOKEN"}
        env["APIFY_TOKEN"] = "not-a-real-token"
        for path in sorted(st_dir.glob("*.py")):
            self.assertIn(path.name, readme_text)
            self.assertFalse((STARTERS_DIR / path.name).exists(), f"{path.name} is also in starters/python/")
            self.assertIn('"""RETIRED on December 26, 2026', path.read_text(encoding="utf-8"))
            # Even with a token set, a retired starter stops before any request.
            res = subprocess.run(
                [sys.executable, str(path)], env=env, capture_output=True, text=True, check=False
            )
            self.assertEqual(res.returncode, 2, f"{path.name}: {res.stderr}")
            self.assertIn("retired", res.stderr)
            self.assertEqual(res.stdout, "")


class TestAffiliateScript(unittest.TestCase):
    def test_repo_affiliate_links_up_to_date(self) -> None:
        res = subprocess.run(
            [sys.executable, str(AFFILIATE_SCRIPT), "--code", "wn3iw2", "--check", "--root", str(REPO_ROOT)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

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

    def _run_node_code(self, workflow_name: str, node_id: str, sample_rows: list[dict], cfg: dict | None = None) -> list[dict]:
        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node binary is not available")
        wf = json.loads((WORKFLOWS_DIR / workflow_name).read_text(encoding="utf-8"))
        target_node = next(n for n in wf["nodes"] if n["id"] == node_id)
        js_code = target_node["parameters"]["jsCode"]
        wrapped_rows = [{"json": row} for row in sample_rows]
        cfg_json = json.dumps(cfg or {})
        harness = (
            f"const sample = {json.dumps(wrapped_rows)};\n"
            f"const cfg = {cfg_json};\n"
            "const $ = () => ({ first: () => ({ json: cfg }) });\n"
            "const $input = { all: () => sample };\n"
            f"const fn = new Function('$', '$input', {json.dumps(js_code)});\n"
            "console.log(JSON.stringify(fn($, $input)));\n"
        )
        res = subprocess.run([node_bin, "-e", harness], capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_shopify_starter_dry_run(self) -> None:
        data = self._run_dry("enrich_shopify_leads.py")
        self.assertIn("potent_armadillo_rf6~ecommerce-store-checker/", data["endpoint"])
        self.assertEqual(data["payload"]["onlyPlatform"], "Shopify")
        self.assertEqual(
            set(data["payload"]),
            {"stores", "checkContactPages", "checkSitemap", "checkProductSample", "onlyPlatform", "maxConcurrency"},
        )

    def test_ats_starter_dry_run(self) -> None:
        data = self._run_dry("track_competitor_hiring.py")
        self.assertEqual(len(data["calls"]), 1)
        call = data["calls"][0]
        self.assertEqual(call["actor"], "potent_armadillo_rf6~career-site-jobs-scraper")
        self.assertIn("potent_armadillo_rf6~career-site-jobs-scraper/", call["endpoint"])
        payload = call["payload"]
        # One Actor takes names, Workday URLs and SmartRecruiters companies in one list.
        self.assertEqual(
            payload["companies"],
            [
                "stripe",
                "openai",
                "linear",
                "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
                "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
                "smartrecruiters:BoschGroup",
                "smartrecruiters:Equinox",
            ],
        )
        self.assertEqual(
            set(payload),
            {"companies", "keywords", "remoteOnly", "maxJobsPerCompany", "maxItems", "includeDescription"},
        )
        self.assertEqual(payload["maxItems"], 200)

    def test_ats_workflow_calls_one_actor_with_same_input_as_starter(self) -> None:
        wf = json.loads(
            (WORKFLOWS_DIR / "02-daily-competitor-ats-hiring-salary-radar-slack.json").read_text(encoding="utf-8")
        )
        apify_nodes = [
            n for n in wf["nodes"]
            if n["type"] == "n8n-nodes-base.httpRequest" and "api.apify.com" in n["parameters"].get("url", "")
        ]
        self.assertEqual(len(apify_nodes), 1)
        self.assertIn("potent_armadillo_rf6~career-site-jobs-scraper/", apify_nodes[0]["parameters"]["url"])
        starter_payload = self._run_dry("track_competitor_hiring.py")["calls"][0]["payload"]
        body = apify_nodes[0]["parameters"]["jsonBody"]
        for key in starter_payload:
            self.assertIn(f"{key}: $json.{key}", body)
        set_node = next(n for n in wf["nodes"] if n["id"] == "wf02-set-targets")
        assigned = {a["name"]: a["value"] for a in set_node["parameters"]["assignments"]["assignments"]}
        self.assertEqual(set(assigned), set(starter_payload))
        for target in starter_payload["companies"]:
            self.assertIn(f'"{target}"', assigned["companies"])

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
        self.assertIn("potent_armadillo_rf6~ecommerce-store-checker/", data["endpoint"])
        self.assertEqual(data["payload"]["onlyPlatform"], "WooCommerce")
        self.assertEqual(
            set(data["payload"]),
            {"stores", "checkContactPages", "checkSitemap", "checkProductSample", "onlyPlatform", "maxConcurrency"},
        )

    def test_store_checker_real_schema_python_and_js(self) -> None:
        # Rows shaped like the merged Actor's output: one schema for both platforms,
        # with plugins in installedApps.
        base = {
            "status": "ok",
            "isShopify": False,
            "isWooCommerce": False,
            "isWordPress": False,
            "emails": [],
            "phones": [],
            "socialLinks": {},
            "installedApps": [],
            "themeName": None,
            "myshopifyDomain": None,
            "contactPageUrl": None,
            "estimatedProductCount": None,
            "estimatedCollectionCount": None,
            "currency": None,
            "charged": True,
        }
        woo_row = {
            **base,
            "domain": "woo.example",
            "url": "https://woo.example/",
            "platform": "WooCommerce",
            "isWooCommerce": True,
            "isWordPress": True,
            "brandName": "Woo Example",
            "emails": ["hello@woo.example"],
            "socialLinks": {"instagram": "https://instagram.com/wooexample"},
            "installedApps": ["Klaviyo", "Elementor", "Yoast SEO"],
            "themeName": "hello-elementor",
            "estimatedProductCount": 117,
            "estimatedCollectionCount": 12,
            "currency": "USD",
        }
        shopify_row = {
            **base,
            "domain": "shop.example",
            "url": "https://shop.example/",
            "platform": "Shopify",
            "isShopify": True,
            "brandName": "Shop Example",
            "emails": ["support@shop.example"],
            "installedApps": ["Klaviyo", "Shop Pay"],
            "myshopifyDomain": "shop-example.myshopify.com",
            "estimatedProductCount": 40,
            "estimatedCollectionCount": 6,
            "currency": "USD",
        }

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import enrich_shopify_leads
            import woocommerce_store_leads
        finally:
            sys.path.pop(0)

        woo_py = woocommerce_store_leads.normalize_lead_rows([woo_row, shopify_row], qualified_only=True)
        self.assertEqual([r["domain"] for r in woo_py], ["woo.example"])
        self.assertEqual(woo_py[0]["installedApps"], "Klaviyo, Elementor, Yoast SEO")
        self.assertEqual(woo_py[0]["estimatedCollectionCount"], 12)
        self.assertEqual(woo_py[0]["themeName"], "hello-elementor")
        self.assertNotIn("installedPlugins", woo_py[0])

        shop_py = enrich_shopify_leads.normalize_lead_rows([woo_row, shopify_row], qualified_only=True)
        self.assertEqual([r["domain"] for r in shop_py], ["shop.example"])
        self.assertTrue(shop_py[0]["hasKlaviyo"])
        self.assertEqual(shop_py[0]["myshopifyDomain"], "shop-example.myshopify.com")

        woo_js = self._run_node_code("04-woocommerce-wordpress-store-leads-crm.json", "wf04-code-format", [woo_row])
        crm = woo_js[0]["json"]["crmPayload"]
        self.assertEqual(crm["installedApps"], ["Klaviyo", "Elementor", "Yoast SEO"])
        self.assertEqual(crm["estimatedCollectionCount"], 12)
        self.assertEqual(crm["themeName"], "hello-elementor")
        self.assertNotIn("installedPlugins", crm)
        self.assertIn("3 apps and plugins", woo_js[0]["json"]["slackText"])

        shop_js = self._run_node_code("01-shopify-klaviyo-lead-enrichment-sheets.json", "wf01-code-format", [shopify_row])
        self.assertEqual(shop_js[0]["json"]["installedApps"], "Klaviyo, Shop Pay")
        self.assertTrue(shop_js[0]["json"]["hasKlaviyo"])

        # The batch node sends only fields the merged Actor accepts.
        batches = self._run_node_code(
            "01-shopify-klaviyo-lead-enrichment-sheets.json", "wf01-code-batch", [{"domain": "https://Shop.Example/x"}]
        )
        self.assertEqual(
            batches[0]["json"],
            {
                "stores": ["shop.example"],
                "checkContactPages": True,
                "checkSitemap": True,
                "checkProductSample": False,
                "onlyPlatform": "Shopify",
                "maxConcurrency": 4,
            },
        )

    def test_bluesky_starter_dry_run(self) -> None:
        data = self._run_dry("bluesky_social_monitor.py")
        self.assertIn("potent_armadillo_rf6~bluesky-social-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["includePosts"])
        self.assertEqual(data["payload"]["minLikes"], 10)
        self.assertEqual(data["payload"]["handles"], ["bsky.app", "safety.bsky.app"])

    def test_apple_podcasts_starter_dry_run(self) -> None:
        data = self._run_dry("apple_podcasts_outreach.py")
        self.assertIn("potent_armadillo_rf6~apple-podcasts-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["includeTopCharts"])
        self.assertTrue(data["payload"]["includeRssDetails"])
        self.assertFalse(data["payload"]["includeEpisodes"])

    def test_bluesky_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "recordType": "profile",
                "did": "did:plc:acme123",
                "handle": "acme.bsky.social",
                "displayName": "Acme Cloud",
                "profileUrl": "https://bsky.app/profile/acme.bsky.social",
                "description": "Developer tools. Press: press@acme.dev https://acme.dev",
                "followersCount": 14200,
                "followsCount": 120,
                "postsCount": 430,
                "verified": True,
                "createdAt": "2024-03-01T00:00:00Z",
                "avatarUrl": "https://cdn.bsky.app/avatar.jpg",
                "extractedLinks": ["https://acme.dev"],
                "extractedEmails": ["press@acme.dev"],
                "source": "handle:acme.bsky.social",
                "scrapedAt": "2026-12-06T12:00:00+00:00",
            },
            {
                "recordType": "profile",
                "did": "did:plc:noemail999",
                "handle": "quiet.bsky.social",
                "displayName": "Quiet Account",
                "profileUrl": "https://bsky.app/profile/quiet.bsky.social",
                "description": "No email here",
                "followersCount": 500,
                "extractedLinks": [],
                "extractedEmails": [],
                "source": "handle:quiet.bsky.social",
                "scrapedAt": "2026-12-06T12:00:00+00:00",
            },
            {
                "recordType": "post",
                "uri": "at://did:plc:acme123/app.bsky.feed.post/3kpost1",
                "cid": "bafy1",
                "postUrl": "https://bsky.app/profile/acme.bsky.social/post/3kpost1",
                "authorDid": "did:plc:acme123",
                "authorHandle": "acme.bsky.social",
                "authorDisplayName": "Acme Cloud",
                "text": "Launching our open-source SDK today! #devtools",
                "createdAt": "2026-12-06T10:00:00Z",
                "likeCount": 42,
                "repostCount": 9,
                "replyCount": 4,
                "quoteCount": 2,
                "isRepost": False,
                "isReply": False,
                "langs": ["en"],
                "hashtags": ["devtools"],
                "externalUrl": "https://acme.dev/sdk",
                "externalTitle": "Acme SDK",
                "hasMedia": False,
                "source": "feed:acme.bsky.social",
                "scrapedAt": "2026-12-06T12:00:00+00:00",
            },
            {
                "recordType": "post",
                "uri": "at://did:plc:acme123/app.bsky.feed.post/3klow",
                "cid": "bafy2",
                "postUrl": "https://bsky.app/profile/acme.bsky.social/post/3klow",
                "authorDid": "did:plc:acme123",
                "authorHandle": "acme.bsky.social",
                "authorDisplayName": "Acme Cloud",
                "text": "Low engagement post",
                "likeCount": 3,
                "repostCount": 0,
                "replyCount": 0,
                "quoteCount": 0,
                "isRepost": False,
                "isReply": False,
                "hashtags": [],
                "source": "feed:acme.bsky.social",
            },
            {
                "recordType": "reply",
                "uri": "at://did:plc:other/app.bsky.feed.post/3kreply",
                "postUrl": "https://bsky.app/profile/other.bsky.social/post/3kreply",
                "authorHandle": "other.bsky.social",
                "text": "Great launch!",
                "likeCount": 25,
                "isReply": True,
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import bluesky_social_monitor as bsky_mod
        finally:
            sys.path.pop(0)

        py_rows = bsky_mod.normalize_bluesky_rows(sample_rows, min_likes=10, qualified_only=True)
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["recordType"], "profile")
        self.assertEqual(py_rows[0]["contactEmails"], "press@acme.dev")
        self.assertEqual(py_rows[0]["dedupeKey"], "bsky:profile:did:plc:acme123")
        self.assertEqual(py_rows[1]["recordType"], "post")
        self.assertEqual(py_rows[1]["likeCount"], 42)
        self.assertEqual(py_rows[1]["hashtags"], "devtools")

        js_filtered = self._run_node_code(
            "06-bluesky-social-brand-monitor.json",
            "wf06-code-filter",
            sample_rows,
            {"minLikes": 10},
        )
        self.assertEqual(len(js_filtered), 2)
        self.assertEqual(js_filtered[0]["json"]["recordType"], "profile")
        self.assertEqual(js_filtered[0]["json"]["contactEmails"], "press@acme.dev")
        self.assertEqual(js_filtered[1]["json"]["recordType"], "post")
        self.assertEqual(js_filtered[1]["json"]["likeCount"], 42)

        js_slack = self._run_node_code(
            "06-bluesky-social-brand-monitor.json",
            "wf06-code-slack",
            [item["json"] for item in js_filtered],
        )
        self.assertEqual(len(js_slack), 1)
        self.assertEqual(js_slack[0]["json"]["bioLeadCount"], 1)
        self.assertEqual(js_slack[0]["json"]["postCount"], 1)

    def test_apple_podcasts_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "recordType": "show",
                "podcastId": "1200361736",
                "title": "The Tech Strategy Show",
                "artistName": "Acme Media",
                "collectionViewUrl": "https://podcasts.apple.com/us/podcast/id1200361736",
                "feedUrl": "https://feeds.example.com/tech-strategy.xml",
                "websiteUrl": "https://techstrategy.fm",
                "ownerName": "Jane Host",
                "ownerEmail": "sponsors@techstrategy.fm",
                "description": "Weekly deep dives on developer products.",
                "primaryGenre": "Technology",
                "genres": ["Technology", "Business"],
                "trackCount": 215,
                "country": "us",
                "language": "en-us",
                "explicit": False,
                "chartRank": 4,
                "source": "top_charts:us",
                "scrapedAt": "2026-12-06T12:00:00+00:00",
            },
            {
                "recordType": "show",
                "podcastId": "999999999",
                "title": "No Email Podcast",
                "artistName": "Anonymous",
                "ownerEmail": None,
                "genres": ["Comedy"],
                "chartRank": 2,
                "source": "top_charts:us",
            },
            {
                "recordType": "episode",
                "podcastId": "1200361736",
                "podcastTitle": "The Tech Strategy Show",
                "episodeGuid": "ep-215",
                "title": "Episode 215",
                "source": "rss",
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import apple_podcasts_outreach as pod_mod
        finally:
            sys.path.pop(0)

        py_rows = pod_mod.normalize_podcast_outreach_rows(sample_rows, require_email=True)
        self.assertEqual(len(py_rows), 1)
        self.assertEqual(py_rows[0]["dedupeKey"], "pod:1200361736")
        self.assertEqual(py_rows[0]["ownerEmail"], "sponsors@techstrategy.fm")
        self.assertEqual(py_rows[0]["genres"], "Technology, Business")
        self.assertEqual(py_rows[0]["chartRank"], 4)

        js_filtered = self._run_node_code(
            "07-apple-podcasts-outreach-emails-crm.json",
            "wf07-code-filter",
            sample_rows,
        )
        self.assertEqual(len(js_filtered), 1)
        j = js_filtered[0]["json"]
        self.assertEqual(j["dedupeKey"], "pod:1200361736")
        self.assertEqual(j["ownerEmail"], "sponsors@techstrategy.fm")
        self.assertEqual(j["genres"], "Technology, Business")
        self.assertEqual(j["chartRank"], 4)

        js_slack = self._run_node_code(
            "07-apple-podcasts-outreach-emails-crm.json",
            "wf07-code-slack",
            [j],
        )
        self.assertEqual(len(js_slack), 1)
        self.assertEqual(js_slack[0]["json"]["totalShows"], 1)

    def test_yc_startups_starter_dry_run(self) -> None:
        data = self._run_dry("yc_startups_leads.py")
        self.assertIn("potent_armadillo_rf6~yc-companies-scraper/", data["endpoint"])
        self.assertEqual(data["payload"]["dataset"], "hiring")
        self.assertTrue(data["payload"]["onlyHiring"])
        self.assertEqual(data["payload"]["industries"], ["B2B"])
        self.assertEqual(data["payload"]["statuses"], ["Active"])
        self.assertEqual(data["payload"]["minTeamSize"], 5)
        self.assertEqual(data["payload"]["maxTeamSize"], 250)

    def test_usaspending_govcon_starter_dry_run(self) -> None:
        data = self._run_dry("usaspending_govcon_radar.py")
        self.assertIn("potent_armadillo_rf6~federal-contracts-expiring-awards/", data["endpoint"])
        self.assertEqual(data["payload"]["mode"], "awards")
        self.assertNotIn("maxAwardAmountUsd", data["payload"])
        self.assertEqual(data["payload"]["awardTypeCodes"], ["A", "B", "C", "D"])
        self.assertEqual(data["payload"]["minAwardAmountUsd"], 100000.0)
        self.assertTrue(data["payload"]["includeAwardDetails"])
        self.assertEqual(data["payload"]["lookbackDays"], 14)

    def test_yc_startups_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "name": "VectorScale AI",
                "batch": "W25",
                "status": "Active",
                "stage": "Early",
                "isHiring": True,
                "teamSize": 18,
                "industry": "B2B",
                "subindustry": "Engineering, Product and Design",
                "oneLiner": "Distributed inference engine for enterprise teams.",
                "allLocations": "San Francisco, CA, USA",
                "website": "https://vectorscale.ai",
                "ycUrl": "https://www.ycombinator.com/companies/vectorscale-ai",
                "topCompany": False,
                "nonprofit": False,
                "launchedAt": 1738368000,
                "tags": ["Artificial Intelligence", "B2B", "Infrastructure"],
            },
            {
                "name": "ScaleFlow Ops",
                "batch": "S21",
                "status": "Active",
                "stage": "Growth",
                "isHiring": True,
                "teamSize": 95,
                "industry": "B2B",
                "subindustry": "Operations",
                "oneLiner": "Automated compliance workflows for regulated SaaS.",
                "allLocations": "New York, NY, USA",
                "website": "https://scaleflow.io",
                "ycUrl": "https://www.ycombinator.com/companies/scaleflow-ops",
                "topCompany": True,
                "nonprofit": False,
                "launchedAt": 1625097600,
                "tags": ["B2B", "Compliance", "SaaS"],
            },
            {
                "name": "OpenCare Foundation",
                "batch": "W24",
                "status": "Active",
                "stage": "Early",
                "isHiring": True,
                "teamSize": 12,
                "industry": "Healthcare",
                "subindustry": "Nonprofit",
                "oneLiner": "Public health clinics software.",
                "allLocations": "Remote",
                "website": "https://opencare.org",
                "ycUrl": "https://www.ycombinator.com/companies/opencare-foundation",
                "topCompany": False,
                "nonprofit": True,
                "launchedAt": 1706745600,
                "tags": ["Nonprofit"],
            },
            {
                "name": "Quiet Labs",
                "batch": "S24",
                "status": "Active",
                "stage": "Early",
                "isHiring": False,
                "teamSize": 10,
                "industry": "B2B",
                "subindustry": "Analytics",
                "oneLiner": "Not hiring right now.",
                "allLocations": "San Francisco, CA, USA",
                "website": "https://quietlabs.dev",
                "ycUrl": "https://www.ycombinator.com/companies/quiet-labs",
                "topCompany": False,
                "nonprofit": False,
                "launchedAt": 1719792000,
                "tags": ["Analytics"],
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import yc_startups_leads as yc_mod
        finally:
            sys.path.pop(0)

        py_rows = yc_mod.normalize_yc_company_rows(
            sample_rows,
            hiring_only=True,
            exclude_nonprofits=True,
            min_team_size=5,
        )
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["name"], "ScaleFlow Ops")
        self.assertTrue(py_rows[0]["topCompany"])
        self.assertEqual(py_rows[0]["teamSize"], 95)
        self.assertEqual(py_rows[1]["name"], "VectorScale AI")
        self.assertEqual(py_rows[1]["tags"], ["Artificial Intelligence", "B2B", "Infrastructure"])

        js_out = self._run_node_code(
            "11-yc-startups-hiring-leads-crm.json",
            "wf11-code-filter",
            sample_rows,
            {"minTeamSize": 5, "onlyHiring": True},
        )
        self.assertEqual(len(js_out), 2)
        j0 = js_out[0]["json"]
        self.assertEqual(j0["name"], "ScaleFlow Ops")
        self.assertTrue(j0["topCompany"])
        self.assertEqual(j0["tagsText"], "B2B, Compliance, SaaS")
        self.assertEqual(j0["crmPayload"]["ycUrl"], sample_rows[1]["ycUrl"])
        self.assertEqual(js_out[1]["json"]["name"], "VectorScale AI")

    def test_usaspending_govcon_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "awardId": "W911QY26C0042",
                "recipientName": "Apex Cyber Defense LLC",
                "recipientUei": "K8M3N9P2Q4R1",
                "awardAmount": 2450000,
                "awardingAgency": "Department of Defense",
                "awardingSubAgency": "Department of the Army",
                "contractAwardType": "Definitive Contract",
                "startDate": "2026-12-01",
                "endDate": "2028-11-30",
                "placeOfPerformanceState": "VA",
                "naicsCode": "541512",
                "pscCode": "D310",
                "description": "Zero-trust cloud security engineering support",
                "usaspendingUrl": "https://www.usaspending.gov/award/CONT_AWD_W911QY26C0042",
                "generatedInternalId": "CONT_AWD_W911QY26C0042",
            },
            {
                "awardId": "GS35F0119Y",
                "recipientName": "Federal AI Systems Inc.",
                "recipientUei": "M4P8L2W9Z1Q7",
                "awardAmount": 850000,
                "awardingAgency": "General Services Administration",
                "awardingSubAgency": "Federal Acquisition Service",
                "contractAwardType": "Delivery Order",
                "startDate": "2026-12-03",
                "endDate": "2027-12-02",
                "placeOfPerformanceState": "MD",
                "naicsCode": "541511",
                "pscCode": "DA01",
                "description": "Custom AI workflow modernization",
                "usaspendingUrl": "https://www.usaspending.gov/award/CONT_AWD_GS35F0119Y",
                "generatedInternalId": "CONT_AWD_GS35F0119Y",
            },
            {
                "awardId": "TINY0001",
                "recipientName": "Small Vendor Co",
                "recipientUei": "X1Y2Z3A4B5C6",
                "awardAmount": 25000,
                "awardingAgency": "Department of Commerce",
                "placeOfPerformanceState": "DC",
                "naicsCode": "541519",
                "generatedInternalId": "CONT_AWD_TINY0001",
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import usaspending_govcon_radar as gov_mod
        finally:
            sys.path.pop(0)

        py_rows = gov_mod.normalize_govcon_award_rows(sample_rows, min_award_amount_usd=100000)
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["awardId"], "W911QY26C0042")
        self.assertEqual(py_rows[0]["recipientUei"], "K8M3N9P2Q4R1")
        self.assertEqual(py_rows[0]["awardAmount"], 2450000)
        self.assertEqual(py_rows[1]["awardId"], "GS35F0119Y")

        js_filtered = self._run_node_code(
            "12-usaspending-govcon-awards-radar.json",
            "wf12-code-filter",
            sample_rows,
            {"minAwardAmountUsd": 100000},
        )
        self.assertEqual(len(js_filtered), 2)
        j0 = js_filtered[0]["json"]
        self.assertEqual(j0["awardId"], "W911QY26C0042")
        self.assertEqual(j0["awardAmount"], 2450000)
        self.assertEqual(j0["crmPayload"]["recipientUei"], "K8M3N9P2Q4R1")
        self.assertEqual(js_filtered[1]["json"]["awardId"], "GS35F0119Y")

        js_slack = self._run_node_code(
            "12-usaspending-govcon-awards-radar.json",
            "wf12-code-slack",
            [item["json"] for item in js_filtered],
        )
        self.assertEqual(len(js_slack), 1)
        self.assertEqual(js_slack[0]["json"]["totalAwards"], 2)
        self.assertEqual(js_slack[0]["json"]["totalAwardVolumeUsd"], 3300000)
        self.assertIn("Apex Cyber Defense LLC", js_slack[0]["json"]["slackBlocks"][3]["text"]["text"])


if __name__ == "__main__":
    unittest.main()
