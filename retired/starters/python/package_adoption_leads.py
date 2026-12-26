#!/usr/bin/env python3
"""RETIRED on December 26, 2026: the Apify Actor this script calls is being unpublished.

This script is kept for reference only. It stops with a notice unless you pass
--dry-run, which only prints the request it used to send.

Original description: Zero-dependency npm & PyPI package adoption & maintainer leads starter.

Calls the Apify Package Registry Intel Actor (`potent_armadillo_rf6~package-registry-intel-actor`)
via `run-sync-get-dataset-items`, ranks fast-growing packages by `weeklyDownloads` descending,
flags qualified maintainer leads, and exports normalized rows to CSV or JSON.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ACTOR_API_ID = "potent_armadillo_rf6~package-registry-intel-actor"
DEFAULT_NPM_QUERIES = ["mcp", "ai-agent", "llm-sdk"]
DEFAULT_PYPI_PACKAGES = ["mcp", "pydantic-ai", "fastmcp"]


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


def _to_score(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return round(float(value), 4)


def normalize_package_rows(
    raw_rows: list[dict[str, Any]],
    *,
    min_weekly_downloads: int = 10000,
    qualified_only: bool = True,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    packages: list[dict[str, Any]] = []

    for row in raw_rows:
        registry = str(row.get("registry") or "").strip().lower()
        package_name = str(row.get("packageName") or "").strip()
        if not package_name:
            continue

        dedupe_key = f"pkg:{registry or 'unknown'}:{package_name.lower()}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        weekly_downloads = _to_int(row.get("weeklyDownloads"), 0) or 0
        monthly_downloads = _to_int(row.get("monthlyDownloads"), 0) or 0
        dependents_count = _to_int(row.get("dependentsCount"))

        lead_maintainer_name = str(row.get("leadMaintainerName") or "").strip()
        lead_maintainer_email = str(row.get("leadMaintainerEmail") or "").strip()
        repository_url = str(row.get("repositoryUrl") or "").strip()
        registry_url = str(row.get("registryUrl") or "").strip()

        has_maintainer_contact = bool(lead_maintainer_email or repository_url)
        is_qualified_lead = weekly_downloads >= min_weekly_downloads and has_maintainer_contact

        if qualified_only and not is_qualified_lead:
            continue

        packages.append(
            {
                "dedupeKey": dedupe_key,
                "registry": registry,
                "packageName": package_name,
                "latestVersion": str(row.get("latestVersion") or "").strip(),
                "weeklyDownloads": weekly_downloads,
                "monthlyDownloads": monthly_downloads,
                "dependentsCount": dependents_count,
                "qualityScore": _to_score(row.get("qualityScore")),
                "popularityScore": _to_score(row.get("popularityScore")),
                "maintenanceScore": _to_score(row.get("maintenanceScore")),
                "license": str(row.get("license") or "").strip(),
                "leadMaintainerName": lead_maintainer_name,
                "leadMaintainerEmail": lead_maintainer_email,
                "lastPublishedAt": str(row.get("lastPublishedAt") or "").strip(),
                "repositoryUrl": repository_url,
                "registryUrl": registry_url,
                "description": " ".join(str(row.get("description") or "").split()),
                "hasMaintainerContact": has_maintainer_contact,
                "isQualifiedMaintainerLead": is_qualified_lead,
            }
        )

    packages.sort(
        key=lambda r: (int(r["weeklyDownloads"]), int(r["monthlyDownloads"])),
        reverse=True,
    )
    return packages


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "registry",
        "packageName",
        "latestVersion",
        "weeklyDownloads",
        "monthlyDownloads",
        "dependentsCount",
        "qualityScore",
        "popularityScore",
        "maintenanceScore",
        "license",
        "leadMaintainerName",
        "leadMaintainerEmail",
        "lastPublishedAt",
        "repositoryUrl",
        "registryUrl",
        "description",
        "hasMaintainerContact",
        "isQualifiedMaintainerLead",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            for num_key in ("dependentsCount", "qualityScore", "popularityScore", "maintenanceScore"):
                if csv_row.get(num_key) is None:
                    csv_row[num_key] = ""
            writer.writerow(csv_row)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Discover fast-growing npm & PyPI packages and maintainer leads via Apify."
    )
    parser.add_argument(
        "--npm-queries",
        nargs="*",
        default=DEFAULT_NPM_QUERIES,
        help="npm search queries (default: mcp ai-agent llm-sdk).",
    )
    parser.add_argument(
        "--npm-packages",
        nargs="*",
        default=[],
        help="Optional explicit npm package names.",
    )
    parser.add_argument(
        "--pypi-packages",
        nargs="*",
        default=DEFAULT_PYPI_PACKAGES,
        help="PyPI package names (default: mcp pydantic-ai fastmcp).",
    )
    parser.add_argument(
        "--min-weekly-downloads",
        type=int,
        default=10000,
        help="Minimum weekly downloads for qualified lead routing (default: 10000).",
    )
    parser.add_argument(
        "--no-download-stats",
        action="store_true",
        help="Skip download volume lookups (includeDownloadStats=false).",
    )
    parser.add_argument(
        "--max-packages-per-query",
        type=int,
        default=20,
        help="Maximum packages per npm query (default: 20).",
    )
    parser.add_argument("--max-items", type=int, default=50, help="Hard item cap (default: 50).")
    parser.add_argument("--concurrency", type=int, default=5, help="Registry request concurrency (default: 5).")
    parser.add_argument(
        "--all-packages",
        action="store_true",
        help="Export all returned packages without qualified maintainer lead filtering.",
    )
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="package_adoption_leads.csv",
        help="Output file path (default: package_adoption_leads.csv).",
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
        "npmQueries": list(args.npm_queries),
        "npmPackages": list(args.npm_packages),
        "pypiPackages": list(args.pypi_packages),
        "minWeeklyDownloads": args.min_weekly_downloads,
        "includeDownloadStats": not args.no_download_stats,
        "maxPackagesPerQuery": args.max_packages_per_query,
        "maxItems": args.max_items,
        "concurrency": args.concurrency,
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

    raw_rows = call_apify_sync(endpoint, payload, token, args.timeout)
    packages = normalize_package_rows(
        raw_rows,
        min_weekly_downloads=args.min_weekly_downloads,
        qualified_only=not args.all_packages,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "package_adoption_leads.csv":
        output_path = Path("package_adoption_leads.json")

    write_output(packages, output_path, args.format)
    print(f"Wrote {len(packages)} package adoption leads (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
