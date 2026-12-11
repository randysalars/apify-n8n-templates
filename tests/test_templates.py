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
    "potent_armadillo_rf6~bluesky-social-intel-actor",
    "potent_armadillo_rf6~hacker-news-intel-actor",
    "potent_armadillo_rf6~apple-podcasts-intel-actor",
    "potent_armadillo_rf6~steam-games-intel-actor",
    "potent_armadillo_rf6~sec-form-d-intel-actor",
    "potent_armadillo_rf6~github-repo-intel-actor",
    "potent_armadillo_rf6~yc-companies-intel-actor",
    "potent_armadillo_rf6~usaspending-contracts-intel-actor",
    "potent_armadillo_rf6~package-registry-intel-actor",
}

LIVE_STORE_SLUGS = {
    "shopify-store-intel-actor",
    "ats-jobs-intel-actor",
    "workday-smartrecruiters-ats-actor",
    "app-store-intel-actor",
    "google-play-intel-actor",
    "woocommerce-store-intel-actor",
    "bluesky-social-intel-actor",
    "hacker-news-intel-actor",
    "apple-podcasts-intel-actor",
    "steam-games-intel-actor",
    "sec-form-d-intel-actor",
    "github-repo-intel-actor",
    "yc-companies-intel-actor",
    "usaspending-contracts-intel-actor",
    "package-registry-intel-actor",
}

PENDING_STORE_SLUGS: set[str] = set()

EXPECTED_STARTERS = {
    "enrich_shopify_leads.py",
    "track_competitor_hiring.py",
    "mine_app_review_painpoints.py",
    "woocommerce_store_leads.py",
    "hacker_news_hiring_radar.py",
    "bluesky_social_monitor.py",
    "apple_podcasts_outreach.py",
    "steam_deals_tracker.py",
    "sec_form_d_funding_radar.py",
    "github_rising_repos_leads.py",
    "yc_startups_leads.py",
    "usaspending_govcon_radar.py",
    "package_adoption_leads.py",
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
        self.assertEqual(len(wf_files), 13)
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
            "all 13 workflows",
            "15 fast, browserless, Pay-Per-Event Apify Actors",
            "yc-companies-intel-actor",
            "usaspending-contracts-intel-actor",
            "package-registry-intel-actor",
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
            "sec-form-d-intel-actor",
            "github-repo-intel-actor",
            "yc-companies-intel-actor",
            "usaspending-contracts-intel-actor",
            "package-registry-intel-actor",
            "11 suites",
            "15-Actor",
            "Full 15-Actor inventory",
            "`funding`:",
            "`devtools`:",
            "`startups`:",
            "`govcon`:",
            "`packages`:",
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
            "13 workflows",
            "15 Apify Actors",
            "sec-form-d-intel-actor",
            "github-repo-intel-actor",
            "yc-companies-intel-actor",
            "usaspending-contracts-intel-actor",
            "package-registry-intel-actor",
        ):
            self.assertIn(expected, listings_text)

        expected_live_urls = {
            f"https://apify.com/potent_armadillo_rf6/{slug}?fpr=wn3iw2"
            for slug in LIVE_STORE_SLUGS
        }
        found_store_urls = set(STORE_URL_RE.findall(submissions_text))
        self.assertEqual(found_store_urls, expected_live_urls)

    def test_no_pending_actor_store_urls(self) -> None:
        self.assertEqual(len(LIVE_STORE_SLUGS), 15)
        self.assertEqual(len(PENDING_STORE_SLUGS), 0)
        target_files = [
            REPO_ROOT / "README.md",
            *sorted(WORKFLOWS_DIR.glob("*.json")),
            *sorted(STARTERS_DIR.glob("*.py")),
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
        ]
        self.assertGreaterEqual(len(target_files), 31)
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

    def test_steam_starter_dry_run(self) -> None:
        data = self._run_dry("steam_deals_tracker.py")
        self.assertIn("potent_armadillo_rf6~steam-games-intel-actor", data["endpoint"])
        self.assertEqual(data["payload"]["featuredLists"], ["specials", "top_sellers"])
        self.assertTrue(data["payload"]["onlyDiscounted"])
        self.assertEqual(data["payload"]["minDiscountPercent"], 30)
        self.assertTrue(data["payload"]["includePlayerCount"])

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

        js_out = self._run_node_code(
            "05-hacker-news-whos-hiring-radar.json",
            "wf05-code-filter",
            [sample_row],
            {"techKeywords": ["Python", "TypeScript", "Rust"], "requireSalary": True},
        )
        self.assertEqual(len(js_out), 1)
        j = js_out[0]["json"]
        self.assertEqual(j["objectID"], "42999999")
        self.assertEqual(j["dedupeKey"], "hn:42999999")
        self.assertEqual(j["role"], sample_row["headerLine"])
        self.assertEqual(j["location"], "Remote, US, EU")
        self.assertEqual(j["applyUrl"], "https://acme.ai/careers/senior-eng")
        self.assertEqual(j["contactEmails"], "jobs@acme.ai")
        self.assertEqual(j["matchedKeywords"], "Python, TypeScript")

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

    def test_steam_games_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "appId": 1145360,
                "storeUrl": "https://store.steampowered.com/app/1145360/",
                "name": "Hades",
                "type": "game",
                "isFree": False,
                "currency": "USD",
                "initialPrice": 24.99,
                "finalPrice": 9.99,
                "discountPercent": 60,
                "priceFormatted": "$9.99",
                "currentPlayers": 14500,
                "developers": ["Supergiant Games"],
                "publishers": ["Supergiant Games"],
                "releaseDate": "Sep 17, 2020",
                "comingSoon": False,
                "genres": ["Action", "Indie", "RPG"],
                "categories": ["Single-player"],
                "platforms": {"windows": True, "mac": True, "linux": False},
                "metacriticScore": 93,
                "recommendationsTotal": 250000,
                "headerImage": "https://shared.akamai.steamstatic.com/hades.jpg",
                "country": "US",
                "source": "featured:specials",
                "scrapedAt": "2026-12-06T12:00:00+00:00",
            },
            {
                "appId": 999001,
                "storeUrl": "https://store.steampowered.com/app/999001/",
                "name": "Low Player Deal",
                "discountPercent": 75,
                "currentPlayers": 250,
                "platforms": {"windows": True, "mac": False, "linux": False},
            },
            {
                "appId": 999002,
                "storeUrl": "https://store.steampowered.com/app/999002/",
                "name": "Shallow Discount Hit",
                "discountPercent": 15,
                "currentPlayers": 20000,
                "platforms": {"windows": True, "mac": False, "linux": False},
            },
            {
                "appId": 999003,
                "storeUrl": "https://store.steampowered.com/app/999003/",
                "name": "Missing Player Count",
                "discountPercent": 50,
                "currentPlayers": None,
                "platforms": {"windows": True, "mac": False, "linux": False},
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import steam_deals_tracker as steam_mod
        finally:
            sys.path.pop(0)

        py_rows = steam_mod.normalize_steam_deals(
            sample_rows,
            min_discount_percent=30,
            min_current_players=1000,
            require_player_threshold=True,
        )
        self.assertEqual(len(py_rows), 1)
        self.assertEqual(py_rows[0]["dedupeKey"], "steam:1145360")
        self.assertEqual(py_rows[0]["name"], "Hades")
        self.assertEqual(py_rows[0]["discountPercent"], 60)
        self.assertEqual(py_rows[0]["currentPlayers"], 14500)
        self.assertEqual(py_rows[0]["genres"], "Action, Indie, RPG")
        self.assertTrue(py_rows[0]["windows"])
        self.assertFalse(py_rows[0]["linux"])

        js_filtered = self._run_node_code(
            "08-steam-deals-player-count-tracker.json",
            "wf08-code-filter",
            sample_rows,
            {"minCurrentPlayers": 1000, "minDiscountPercent": 30},
        )
        self.assertEqual(len(js_filtered), 1)
        j = js_filtered[0]["json"]
        self.assertEqual(j["dedupeKey"], "steam:1145360")
        self.assertEqual(j["name"], "Hades")
        self.assertEqual(j["discountPercent"], 60)
        self.assertEqual(j["currentPlayers"], 14500)
        self.assertEqual(j["genres"], "Action, Indie, RPG")

        js_alert = self._run_node_code(
            "08-steam-deals-player-count-tracker.json",
            "wf08-code-alert",
            [j],
        )
        self.assertEqual(len(js_alert), 1)
        self.assertEqual(js_alert[0]["json"]["totalDeals"], 1)
        self.assertIn("Hades", js_alert[0]["json"]["discordPayload"]["content"])

    def test_sec_form_d_starter_dry_run(self) -> None:
        data = self._run_dry("sec_form_d_funding_radar.py")
        self.assertIn("potent_armadillo_rf6~sec-form-d-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["excludePooledFunds"])
        self.assertEqual(data["payload"]["minAmountSoldUsd"], 250000.0)
        self.assertEqual(
            data["payload"]["industryGroups"],
            ["Technology", "Biotechnology", "Health Care"],
        )

    def test_github_rising_repos_starter_dry_run(self) -> None:
        data = self._run_dry("github_rising_repos_leads.py")
        self.assertIn("potent_armadillo_rf6~github-repo-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["includeMaintainerProfile"])
        self.assertEqual(data["payload"]["createdWithinDays"], 30)
        self.assertEqual(data["payload"]["minStars"], 50)
        self.assertNotIn("githubToken", data["payload"])

    def test_sec_form_d_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "cik": "0002168683",
                "accessionNumber": "0002168683-26-000001",
                "formType": "D",
                "filingDate": "2026-12-05",
                "entityName": "NovaCloud AI Inc.",
                "industryGroup": "Technology",
                "stateOrCountry": "CA",
                "totalOfferingAmount": 12000000,
                "totalAmountSold": 8500000,
                "totalNumberAlreadyInvested": 14,
                "isPooledInvestmentFund": False,
                "leadContactName": "Elena Vance",
                "relatedPersons": [
                    {
                        "firstName": "Elena",
                        "lastName": "Vance",
                        "fullName": "Elena Vance",
                        "relationships": ["Executive Officer", "Director"],
                        "city": "San Francisco",
                        "state": "CA",
                    }
                ],
                "edgarFilingUrl": "https://www.sec.gov/Archives/edgar/data/2168683/000216868326000001/0002168683-26-000001-index.htm",
            },
            {
                "cik": "0001999001",
                "accessionNumber": "0001999001-26-000002",
                "formType": "D",
                "filingDate": "2026-12-04",
                "entityName": "BioPulse Health Labs",
                "industryGroup": "Health Care",
                "stateOrCountry": "MA",
                "totalOfferingAmount": 5000000,
                "totalAmountSold": 3200000,
                "totalNumberAlreadyInvested": 9,
                "isPooledInvestmentFund": False,
                "leadContactName": "Marcus Chen",
                "relatedPersons": [
                    {
                        "firstName": "Marcus",
                        "lastName": "Chen",
                        "fullName": "Marcus Chen",
                        "relationships": ["Executive Officer"],
                        "city": "Boston",
                        "state": "MA",
                    }
                ],
                "edgarFilingUrl": "https://www.sec.gov/Archives/edgar/data/1999001/000199900126000002/0001999001-26-000002-index.htm",
            },
            {
                "cik": "0001888002",
                "accessionNumber": "0001888002-26-000003",
                "formType": "D",
                "filingDate": "2026-12-04",
                "entityName": "Alpha Hedge Fund LP",
                "industryGroup": "Pooled Investment Fund",
                "stateOrCountry": "NY",
                "totalOfferingAmount": 50000000,
                "totalAmountSold": 25000000,
                "totalNumberAlreadyInvested": 40,
                "isPooledInvestmentFund": True,
                "leadContactName": "Fund GP",
                "relatedPersons": [],
                "edgarFilingUrl": "https://www.sec.gov/Archives/edgar/data/1888002/000188800226000003/index.htm",
            },
            {
                "cik": "0001777003",
                "accessionNumber": "0001777003-26-000004",
                "formType": "D",
                "filingDate": "2026-12-03",
                "entityName": "Sunbelt Commercial Properties LLC",
                "industryGroup": "Real Estate",
                "stateOrCountry": "TX",
                "totalOfferingAmount": 4000000,
                "totalAmountSold": 1500000,
                "totalNumberAlreadyInvested": 6,
                "isPooledInvestmentFund": False,
                "leadContactName": "Pat Broker",
                "relatedPersons": [],
                "edgarFilingUrl": "https://www.sec.gov/Archives/edgar/data/1777003/000177700326000004/index.htm",
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import sec_form_d_funding_radar as formd_mod
        finally:
            sys.path.pop(0)

        py_rows = formd_mod.normalize_form_d_rows(
            sample_rows,
            exclude_pooled=True,
            target_industries_only=True,
            min_amount_sold_usd=250000,
        )
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["entityName"], "NovaCloud AI Inc.")
        self.assertEqual(py_rows[0]["cik"], "0002168683")
        self.assertEqual(py_rows[0]["accessionNumber"], "0002168683-26-000001")
        self.assertEqual(py_rows[0]["industryGroup"], "Technology")
        self.assertEqual(py_rows[0]["stateOrCountry"], "CA")
        self.assertEqual(py_rows[0]["totalOfferingAmount"], 12000000)
        self.assertEqual(py_rows[0]["totalAmountSold"], 8500000)
        self.assertEqual(py_rows[0]["totalNumberAlreadyInvested"], 14)
        self.assertFalse(py_rows[0]["isPooledInvestmentFund"])
        self.assertEqual(py_rows[0]["leadContactName"], "Elena Vance")
        self.assertEqual(len(py_rows[0]["relatedPersons"]), 1)
        self.assertIn("2168683", py_rows[0]["edgarFilingUrl"])
        self.assertEqual(py_rows[1]["entityName"], "BioPulse Health Labs")

        js_out = self._run_node_code(
            "09-sec-form-d-funded-startups-crm-n8n.json",
            "wf09-code-filter",
            sample_rows,
        )
        self.assertEqual(len(js_out), 2)
        j = js_out[0]["json"]
        self.assertEqual(j["entityName"], "NovaCloud AI Inc.")
        self.assertEqual(j["totalAmountSold"], 8500000)
        self.assertEqual(j["totalOfferingAmount"], 12000000)
        self.assertEqual(j["leadContactName"], "Elena Vance")
        self.assertEqual(j["stateOrCountry"], "CA")
        self.assertEqual(j["crmPayload"]["entityName"], "NovaCloud AI Inc.")
        self.assertEqual(j["crmPayload"]["edgarFilingUrl"], sample_rows[0]["edgarFilingUrl"])
        self.assertEqual(js_out[1]["json"]["entityName"], "BioPulse Health Labs")

    def test_github_rising_repos_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "recordType": "repository",
                "repoId": 1001,
                "fullName": "acme-dev/fast-mcp",
                "repoUrl": "https://github.com/acme-dev/fast-mcp",
                "description": "Zero-overhead MCP server toolkit for AI agents",
                "homepageUrl": "https://fastmcp.dev",
                "language": "TypeScript",
                "topics": ["mcp", "devtools", "ai-agent"],
                "stars": 1400,
                "ageDays": 10,
                "starsPerDay": 140.0,
                "archived": False,
                "maintainerName": "Ada Lovelace",
                "maintainerCompany": "Acme DevTools",
                "maintainerEmail": "ada@fastmcp.dev",
                "maintainerTwitter": "adalovelace",
                "maintainerFollowers": 4200,
            },
            {
                "recordType": "repository",
                "repoId": 1002,
                "fullName": "labs-io/agent-sdk",
                "repoUrl": "https://github.com/labs-io/agent-sdk",
                "description": "Lightweight Python SDK for workflow agents",
                "homepageUrl": "https://labs.io",
                "language": "Python",
                "topics": ["sdk", "agent"],
                "stars": 900,
                "ageDays": 30,
                "starsPerDay": 30.0,
                "archived": False,
                "maintainerName": "Grace Hopper",
                "maintainerCompany": "Labs IO",
                "maintainerEmail": "grace@labs.io",
                "maintainerTwitter": "gracehopper",
                "maintainerFollowers": 8100,
            },
            {
                "recordType": "repository",
                "repoId": 1003,
                "fullName": "hobby/notes-app",
                "repoUrl": "https://github.com/hobby/notes-app",
                "description": "Simple markdown notes",
                "homepageUrl": None,
                "language": "JavaScript",
                "topics": ["notes"],
                "stars": 12,
                "ageDays": 20,
                "starsPerDay": 0.6,
                "archived": False,
                "maintainerName": "Hobby Dev",
                "maintainerCompany": None,
                "maintainerEmail": None,
                "maintainerTwitter": None,
                "maintainerFollowers": 15,
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import github_rising_repos_leads as gh_mod
        finally:
            sys.path.pop(0)

        py_rows = gh_mod.normalize_github_repo_rows(
            sample_rows,
            min_stars_per_day=5.0,
            hot_devtools_only=True,
        )
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["fullName"], "acme-dev/fast-mcp")
        self.assertEqual(py_rows[0]["stars"], 1400)
        self.assertEqual(py_rows[0]["starsPerDay"], 140.0)
        self.assertEqual(py_rows[0]["language"], "TypeScript")
        self.assertEqual(py_rows[0]["topics"], ["mcp", "devtools", "ai-agent"])
        self.assertEqual(py_rows[0]["homepageUrl"], "https://fastmcp.dev")
        self.assertEqual(py_rows[0]["maintainerName"], "Ada Lovelace")
        self.assertEqual(py_rows[0]["maintainerCompany"], "Acme DevTools")
        self.assertEqual(py_rows[0]["maintainerEmail"], "ada@fastmcp.dev")
        self.assertEqual(py_rows[0]["maintainerTwitter"], "adalovelace")
        self.assertEqual(py_rows[0]["maintainerFollowers"], 4200)
        self.assertEqual(py_rows[0]["repoUrl"], "https://github.com/acme-dev/fast-mcp")
        self.assertEqual(py_rows[1]["fullName"], "labs-io/agent-sdk")

        js_ranked = self._run_node_code(
            "10-github-rising-repos-maintainer-leads-n8n.json",
            "wf10-code-rank",
            sample_rows,
            {"minStarsPerDay": 5},
        )
        self.assertEqual(len(js_ranked), 3)
        self.assertEqual(js_ranked[0]["json"]["fullName"], "acme-dev/fast-mcp")
        self.assertEqual(js_ranked[0]["json"]["starsPerDay"], 140.0)
        self.assertTrue(js_ranked[0]["json"]["isHotDevToolsLead"])
        self.assertEqual(js_ranked[1]["json"]["fullName"], "labs-io/agent-sdk")
        self.assertTrue(js_ranked[1]["json"]["isHotDevToolsLead"])
        self.assertEqual(js_ranked[2]["json"]["fullName"], "hobby/notes-app")
        self.assertFalse(js_ranked[2]["json"]["isHotDevToolsLead"])

        hot_leads = [item["json"] for item in js_ranked if item["json"]["isHotDevToolsLead"]]
        js_slack = self._run_node_code(
            "10-github-rising-repos-maintainer-leads-n8n.json",
            "wf10-code-slack",
            hot_leads,
        )
        self.assertEqual(len(js_slack), 1)
        self.assertEqual(js_slack[0]["json"]["totalHotLeads"], 2)
        self.assertIn("acme-dev/fast-mcp", js_slack[0]["json"]["slackBlocks"][3]["text"]["text"])

    def test_yc_startups_starter_dry_run(self) -> None:
        data = self._run_dry("yc_startups_leads.py")
        self.assertIn("potent_armadillo_rf6~yc-companies-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["onlyHiring"])
        self.assertEqual(data["payload"]["industries"], ["B2B"])
        self.assertEqual(data["payload"]["statuses"], ["Active"])
        self.assertEqual(data["payload"]["minTeamSize"], 5)
        self.assertEqual(data["payload"]["maxTeamSize"], 250)

    def test_usaspending_govcon_starter_dry_run(self) -> None:
        data = self._run_dry("usaspending_govcon_radar.py")
        self.assertIn("potent_armadillo_rf6~usaspending-contracts-intel-actor", data["endpoint"])
        self.assertEqual(data["payload"]["awardTypeCodes"], ["A", "B", "C", "D"])
        self.assertEqual(data["payload"]["minAwardAmountUsd"], 100000.0)
        self.assertTrue(data["payload"]["includeAwardDetails"])
        self.assertEqual(data["payload"]["lookbackDays"], 14)

    def test_package_adoption_starter_dry_run(self) -> None:
        data = self._run_dry("package_adoption_leads.py")
        self.assertIn("potent_armadillo_rf6~package-registry-intel-actor", data["endpoint"])
        self.assertTrue(data["payload"]["includeDownloadStats"])
        self.assertEqual(data["payload"]["minWeeklyDownloads"], 10000)
        self.assertEqual(data["payload"]["npmQueries"], ["mcp", "ai-agent", "llm-sdk"])
        self.assertEqual(data["payload"]["pypiPackages"], ["mcp", "pydantic-ai", "fastmcp"])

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

    def test_package_adoption_real_schema_python_and_js(self) -> None:
        sample_rows = [
            {
                "registry": "npm",
                "packageName": "@modelcontextprotocol/sdk",
                "latestVersion": "1.12.0",
                "weeklyDownloads": 420000,
                "monthlyDownloads": 1650000,
                "dependentsCount": 890,
                "qualityScore": 0.94,
                "popularityScore": 0.91,
                "maintenanceScore": 0.98,
                "license": "MIT",
                "leadMaintainerName": "Justin Spahr-Summers",
                "leadMaintainerEmail": "maintainers@modelcontextprotocol.io",
                "lastPublishedAt": "2026-12-04T18:20:00Z",
                "repositoryUrl": "https://github.com/modelcontextprotocol/typescript-sdk",
                "registryUrl": "https://www.npmjs.com/package/@modelcontextprotocol/sdk",
                "description": "TypeScript SDK for Model Context Protocol servers and clients",
            },
            {
                "registry": "pypi",
                "packageName": "fastmcp",
                "latestVersion": "2.4.1",
                "weeklyDownloads": 185000,
                "monthlyDownloads": 710000,
                "dependentsCount": 310,
                "qualityScore": 0.92,
                "popularityScore": 0.88,
                "maintenanceScore": 0.96,
                "license": "Apache-2.0",
                "leadMaintainerName": "Jeremiah Lowin",
                "leadMaintainerEmail": "team@jlowin.dev",
                "lastPublishedAt": "2026-12-05T11:00:00Z",
                "repositoryUrl": "https://github.com/jlowin/fastmcp",
                "registryUrl": "https://pypi.org/project/fastmcp/",
                "description": "The fast, Pythonic way to build MCP servers",
            },
            {
                "registry": "npm",
                "packageName": "tiny-experimental-cli",
                "latestVersion": "0.0.2",
                "weeklyDownloads": 120,
                "monthlyDownloads": 450,
                "leadMaintainerName": "Hobby Author",
                "leadMaintainerEmail": "",
                "repositoryUrl": "",
            },
        ]

        sys.path.insert(0, str(STARTERS_DIR))
        try:
            import package_adoption_leads as pkg_mod
        finally:
            sys.path.pop(0)

        py_rows = pkg_mod.normalize_package_rows(
            sample_rows,
            min_weekly_downloads=10000,
            qualified_only=True,
        )
        self.assertEqual(len(py_rows), 2)
        self.assertEqual(py_rows[0]["packageName"], "@modelcontextprotocol/sdk")
        self.assertEqual(py_rows[0]["weeklyDownloads"], 420000)
        self.assertEqual(py_rows[0]["leadMaintainerEmail"], "maintainers@modelcontextprotocol.io")
        self.assertTrue(py_rows[0]["isQualifiedMaintainerLead"])
        self.assertEqual(py_rows[1]["packageName"], "fastmcp")

        js_ranked = self._run_node_code(
            "13-npm-pypi-package-adoption-leads.json",
            "wf13-code-rank",
            sample_rows,
            {"minWeeklyDownloads": 10000},
        )
        self.assertEqual(len(js_ranked), 3)
        self.assertEqual(js_ranked[0]["json"]["packageName"], "@modelcontextprotocol/sdk")
        self.assertTrue(js_ranked[0]["json"]["isQualifiedMaintainerLead"])
        self.assertEqual(js_ranked[1]["json"]["packageName"], "fastmcp")
        self.assertTrue(js_ranked[1]["json"]["isQualifiedMaintainerLead"])
        self.assertEqual(js_ranked[2]["json"]["packageName"], "tiny-experimental-cli")
        self.assertFalse(js_ranked[2]["json"]["isQualifiedMaintainerLead"])

        qualified = [item["json"] for item in js_ranked if item["json"]["isQualifiedMaintainerLead"]]
        js_slack = self._run_node_code(
            "13-npm-pypi-package-adoption-leads.json",
            "wf13-code-slack",
            qualified,
        )
        self.assertEqual(len(js_slack), 1)
        self.assertEqual(js_slack[0]["json"]["totalQualifiedLeads"], 2)
        self.assertIn("@modelcontextprotocol/sdk", js_slack[0]["json"]["slackBlocks"][3]["text"]["text"])


if __name__ == "__main__":
    unittest.main()
