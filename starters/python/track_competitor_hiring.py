#!/usr/bin/env python3
"""Zero-dependency competitor ATS hiring & salary radar starter.

Calls both Apify ATS Actors:
- `potent_armadillo_rf6~ats-jobs-intel-actor` (Greenhouse, Lever, Ashby)
- `potent_armadillo_rf6~workday-smartrecruiters-ats-actor` (Workday, SmartRecruiters)
via `run-sync-get-dataset-items` and exports normalized roles to CSV or JSON.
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


STARTUP_ATS_ACTOR_ID = "potent_armadillo_rf6~ats-jobs-intel-actor"
ENTERPRISE_ATS_ACTOR_ID = "potent_armadillo_rf6~workday-smartrecruiters-ats-actor"

DEFAULT_COMPANIES = ["stripe", "openai", "linear"]
DEFAULT_WORKDAY_URLS = [
    "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
    "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
]
DEFAULT_SMARTRECRUITERS = ["BoschGroup", "Equinox"]
DEFAULT_KEYWORDS = ["AI", "Staff", "Product", "Engineer"]


def build_endpoint(actor_id: str, timeout: int) -> str:
    return (
        f"https://api.apify.com/v2/acts/{actor_id}"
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


def format_salary_range(sal_min: Any, sal_max: Any, currency: Any) -> str:
    cur = str(currency or "USD")
    if isinstance(sal_min, (int, float)) and isinstance(sal_max, (int, float)):
        return f"{cur} {round(sal_min):,} - {round(sal_max):,}"
    if isinstance(sal_min, (int, float)):
        return f"{cur} {round(sal_min):,}+"
    if isinstance(sal_max, (int, float)):
        return f"Up to {cur} {round(sal_max):,}"
    return ""


def normalize_job_rows(raw_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    normalized: list[dict[str, Any]] = []

    for job in raw_rows:
        title = str(job.get("title") or "").strip()
        if not title:
            continue
        ats = str(job.get("ats") or "unknown")
        company = str(job.get("company") or job.get("companySlug") or "Unknown")
        job_id = str(job.get("jobId") or f"{company}:{title}:{job.get('location') or ''}")
        dedupe_key = f"{ats}:{company}:{job_id}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        sal_min = job.get("salaryMin")
        sal_max = job.get("salaryMax")
        sal_cur = job.get("salaryCurrency") or ""
        salary_range = format_salary_range(sal_min, sal_max, sal_cur)

        normalized.append(
            {
                "dedupeKey": dedupe_key,
                "company": company,
                "ats": ats,
                "jobId": job_id,
                "title": title,
                "department": str(job.get("department") or job.get("team") or ""),
                "location": str(job.get("location") or ""),
                "isRemote": bool(job.get("isRemote")),
                "employmentType": str(job.get("employmentType") or ""),
                "salaryMin": sal_min if sal_min is not None else "",
                "salaryMax": sal_max if sal_max is not None else "",
                "salaryCurrency": str(sal_cur),
                "salaryRange": salary_range,
                "postedAt": str(job.get("publishedAt") or job.get("postedOn") or ""),
                "applyUrl": str(job.get("applyUrl") or job.get("jobUrl") or ""),
            }
        )

    normalized.sort(key=lambda r: (1 if r["salaryRange"] else 0, r["postedAt"]), reverse=True)
    return normalized


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "company",
        "ats",
        "jobId",
        "title",
        "department",
        "location",
        "isRemote",
        "employmentType",
        "salaryMin",
        "salaryMax",
        "salaryCurrency",
        "salaryRange",
        "postedAt",
        "applyUrl",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Track competitor hiring and salary ranges across 5 ATS platforms via Apify."
    )
    parser.add_argument(
        "--companies",
        nargs="*",
        default=None,
        help="Greenhouse/Lever/Ashby company slugs or board URLs.",
    )
    parser.add_argument(
        "--workday-urls",
        nargs="*",
        default=None,
        help="Workday career site URLs.",
    )
    parser.add_argument(
        "--smartrecruiters",
        nargs="*",
        default=None,
        help="SmartRecruiters company slugs or board URLs.",
    )
    parser.add_argument(
        "--keywords",
        nargs="*",
        default=DEFAULT_KEYWORDS,
        help="Role keywords to include (default: AI Staff Product Engineer).",
    )
    parser.add_argument("--remote-only", action="store_true", help="Filter to remote roles only.")
    parser.add_argument(
        "--no-details",
        action="store_true",
        help="Disable detail fetching on Workday/SmartRecruiters (faster, skips salary extraction).",
    )
    parser.add_argument("--max-jobs", type=int, default=15, help="Max jobs per company (default: 15).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="competitor_hiring_radar.csv",
        help="Output file path (default: competitor_hiring_radar.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print exact Apify endpoints and JSON payloads without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    use_defaults = (
        args.companies is None
        and args.workday_urls is None
        and args.smartrecruiters is None
    )
    companies = DEFAULT_COMPANIES if use_defaults else (args.companies or [])
    workday_urls = DEFAULT_WORKDAY_URLS if use_defaults else (args.workday_urls or [])
    smartrecruiters = DEFAULT_SMARTRECRUITERS if use_defaults else (args.smartrecruiters or [])

    calls: list[dict[str, Any]] = []
    if companies:
        calls.append(
            {
                "actor": STARTUP_ATS_ACTOR_ID,
                "endpoint": build_endpoint(STARTUP_ATS_ACTOR_ID, args.timeout),
                "payload": {
                    "companies": companies,
                    "keywords": args.keywords,
                    "remoteOnly": bool(args.remote_only),
                    "maxJobsPerCompany": args.max_jobs,
                    "includeDescription": False,
                },
            }
        )
    if workday_urls or smartrecruiters:
        calls.append(
            {
                "actor": ENTERPRISE_ATS_ACTOR_ID,
                "endpoint": build_endpoint(ENTERPRISE_ATS_ACTOR_ID, args.timeout),
                "payload": {
                    "workdayUrls": workday_urls,
                    "smartrecruitersCompanies": smartrecruiters,
                    "keywords": args.keywords,
                    "remoteOnly": bool(args.remote_only),
                    "includeDetails": not args.no_details,
                    "maxJobsPerCompany": args.max_jobs,
                },
            }
        )

    if not calls:
        print("Error: Provide at least one company, Workday URL, or SmartRecruiters slug.", file=sys.stderr)
        return 1

    if args.dry_run:
        print(json.dumps({"dryRun": True, "method": "POST", "calls": calls}, indent=2))
        return 0

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print(
            "Error: APIFY_TOKEN environment variable is required (or pass --dry-run).",
            file=sys.stderr,
        )
        return 1

    raw_rows: list[dict[str, Any]] = []
    for call in calls:
        raw_rows.extend(call_apify_sync(call["endpoint"], call["payload"], token, args.timeout))

    normalized = normalize_job_rows(raw_rows)
    output_path = Path(args.output)
    if args.format == "json" and args.output == "competitor_hiring_radar.csv":
        output_path = Path("competitor_hiring_radar.json")

    write_output(normalized, output_path, args.format)
    print(f"Wrote {len(normalized)} normalized roles (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
