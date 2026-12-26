#!/usr/bin/env python3
"""RETIRED on December 26, 2026: the Apify Actor this script calls is being unpublished.

This script is kept for reference only. It stops with a notice unless you pass
--dry-run, which only prints the request it used to send.

Original description: Zero-dependency GitHub rising repositories & maintainer leads starter.

Calls the Apify GitHub Repo Intel Actor (`potent_armadillo_rf6~github-repo-intel-actor`)
via `run-sync-get-dataset-items`, ranks rising repositories by `starsPerDay`, flags hot
DevTools leads with maintainer metadata, and exports normalized rows to CSV or JSON.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ACTOR_API_ID = "potent_armadillo_rf6~github-repo-intel-actor"
DEFAULT_QUERIES = ["mcp server", "ai agent", "devtools"]

DEVTOOLS_SIGNAL_RE = re.compile(
    r"\b(devtools|dev-tools|mcp|ai|agent|sdk|cli|llm|api|framework|developer|infra|observability|workflow|automation|testing|compiler)\b",
    re.IGNORECASE,
)


def build_endpoint(timeout: int) -> str:
    return (
        f"https://api.apify.com/v2/acts/{ACTOR_API_ID}"
        f"/run-sync-get-dataset-items?timeout={timeout}"
    )


def call_apify_sync(endpoint: str, payload: dict[str, Any], token: str, timeout: int) -> list[dict[str, Any]]:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout + 20) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Apify API HTTP {exc.code}: {err_body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error calling Apify API: {exc.reason}") from exc

    parsed = json.loads(raw)
    if not isinstance(parsed, list):
        raise RuntimeError(f"Unexpected Apify response type: {type(parsed).__name__}")
    return [row for row in parsed if isinstance(row, dict)]


def _to_int(value: Any, default: int | None = None) -> int | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    return int(value)


def _to_float(value: Any, default: float = 0.0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    return round(float(value), 2)


def normalize_github_repo_rows(
    raw_rows: list[dict[str, Any]],
    *,
    min_stars_per_day: float = 5.0,
    hot_devtools_only: bool = True,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    repos: list[dict[str, Any]] = []

    for row in raw_rows:
        if row.get("archived") is True:
            continue

        full_name = str(row.get("fullName") or "").strip()
        if not full_name:
            continue

        dedupe_key = f"gh:{full_name.lower()}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        stars = _to_int(row.get("stars"), 0) or 0
        stars_per_day = _to_float(row.get("starsPerDay"), 0.0)
        age_days = _to_int(row.get("ageDays"))
        topics_raw = row.get("topics")
        topics = [str(t).strip() for t in topics_raw if str(t).strip()] if isinstance(topics_raw, list) else []
        language = str(row.get("language") or "").strip()
        homepage_url = str(row.get("homepageUrl") or "").strip()
        repo_url = str(row.get("repoUrl") or f"https://github.com/{full_name}").strip()
        description = " ".join(str(row.get("description") or "").split())

        maintainer_name = str(row.get("maintainerName") or "").strip()
        maintainer_company = str(row.get("maintainerCompany") or "").strip()
        maintainer_email = str(row.get("maintainerEmail") or "").strip()
        maintainer_twitter = str(row.get("maintainerTwitter") or "").strip()
        maintainer_followers = _to_int(row.get("maintainerFollowers"))

        signal_text = f"{full_name} {description} {' '.join(topics)} {language}"
        is_devtools_signal = bool(DEVTOOLS_SIGNAL_RE.search(signal_text))
        has_maintainer_contact = bool(maintainer_email or maintainer_twitter or homepage_url)
        is_hot_devtools_lead = stars_per_day >= min_stars_per_day and (
            has_maintainer_contact or is_devtools_signal
        )

        if hot_devtools_only and not is_hot_devtools_lead:
            continue

        repos.append(
            {
                "dedupeKey": dedupe_key,
                "fullName": full_name,
                "stars": stars,
                "starsPerDay": stars_per_day,
                "ageDays": age_days,
                "language": language,
                "topics": topics,
                "homepageUrl": homepage_url,
                "maintainerName": maintainer_name,
                "maintainerCompany": maintainer_company,
                "maintainerEmail": maintainer_email,
                "maintainerTwitter": maintainer_twitter,
                "maintainerFollowers": maintainer_followers,
                "repoUrl": repo_url,
                "description": description,
                "isHotDevToolsLead": is_hot_devtools_lead,
            }
        )

    repos.sort(
        key=lambda r: (float(r["starsPerDay"]), int(r["stars"])),
        reverse=True,
    )
    return repos


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "fullName",
        "stars",
        "starsPerDay",
        "ageDays",
        "language",
        "topics",
        "homepageUrl",
        "maintainerName",
        "maintainerCompany",
        "maintainerEmail",
        "maintainerTwitter",
        "maintainerFollowers",
        "repoUrl",
        "description",
        "isHotDevToolsLead",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            topics = row.get("topics")
            csv_row["topics"] = ", ".join(str(t) for t in topics) if isinstance(topics, list) else str(topics or "")
            for num_key in ("ageDays", "maintainerFollowers"):
                if csv_row.get(num_key) is None:
                    csv_row[num_key] = ""
            writer.writerow(csv_row)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Discover rising GitHub repositories ranked by starsPerDay with maintainer leads via Apify."
    )
    parser.add_argument(
        "--queries",
        nargs="*",
        default=DEFAULT_QUERIES,
        help="GitHub repository search queries (default: 'mcp server' 'ai agent' devtools).",
    )
    parser.add_argument(
        "--repos",
        nargs="*",
        default=[],
        help="Optional explicit owner/repo slugs or GitHub URLs.",
    )
    parser.add_argument("--language", default="", help="Optional primary programming language filter.")
    parser.add_argument("--min-stars", type=int, default=50, help="Minimum GitHub stars (default: 50).")
    parser.add_argument(
        "--created-within-days",
        type=int,
        default=30,
        help="Find rising repositories created within the last N days (default: 30).",
    )
    parser.add_argument(
        "--pushed-within-days",
        type=int,
        default=14,
        help="Filter to repositories pushed within the last N days (default: 14).",
    )
    parser.add_argument(
        "--sort",
        choices=("stars", "updated", "forks", "best-match"),
        default="stars",
        help="GitHub search sort order (default: stars).",
    )
    parser.add_argument(
        "--order",
        choices=("desc", "asc"),
        default="desc",
        help="GitHub search sort direction (default: desc).",
    )
    parser.add_argument(
        "--include-release",
        action="store_true",
        help="Also fetch latest release tag/URL (includeLatestRelease=true).",
    )
    parser.add_argument(
        "--no-maintainer",
        action="store_true",
        help="Skip /users/{owner} maintainer profile enrichment.",
    )
    parser.add_argument(
        "--min-stars-per-day",
        type=float,
        default=5.0,
        help="Minimum starsPerDay velocity for hot DevTools lead filtering (default: 5.0).",
    )
    parser.add_argument(
        "--all-repos",
        action="store_true",
        help="Export all returned repositories without hot DevTools lead filtering.",
    )
    parser.add_argument("--max-items", type=int, default=30, help="Hard item cap (default: 30).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="github_rising_repos_leads.csv",
        help="Output file path (default: github_rising_repos_leads.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print exact Apify endpoint and JSON payload without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not args.dry_run:
        print(
            "This starter is retired: the Apify Actor it calls is being unpublished. "
            "See retired/README.md.",
            file=sys.stderr,
        )
        return 2
    endpoint = build_endpoint(args.timeout)
    payload: dict[str, Any] = {
        "queries": list(args.queries),
        "repos": list(args.repos),
        "language": args.language,
        "minStars": args.min_stars,
        "createdWithinDays": args.created_within_days,
        "pushedWithinDays": args.pushed_within_days,
        "sort": args.sort,
        "order": args.order,
        "includeLatestRelease": bool(args.include_release),
        "includeMaintainerProfile": not args.no_maintainer,
        "maxItems": args.max_items,
    }

    if args.dry_run:
        print(
            json.dumps(
                {
                    "dryRun": True,
                    "method": "POST",
                    "endpoint": endpoint,
                    "payload": payload,
                },
                indent=2,
            )
        )
        return 0

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print(
            "Error: APIFY_TOKEN environment variable is required (or pass --dry-run).",
            file=sys.stderr,
        )
        return 1

    github_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if github_token:
        payload["githubToken"] = github_token

    raw_rows = call_apify_sync(endpoint, payload, token, args.timeout)
    repos = normalize_github_repo_rows(
        raw_rows,
        min_stars_per_day=args.min_stars_per_day,
        hot_devtools_only=not args.all_repos,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "github_rising_repos_leads.csv":
        output_path = Path("github_rising_repos_leads.json")

    write_output(repos, output_path, args.format)
    print(f"Wrote {len(repos)} rising GitHub repos (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
