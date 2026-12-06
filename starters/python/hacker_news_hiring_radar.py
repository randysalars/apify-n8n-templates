#!/usr/bin/env python3
"""Zero-dependency Hacker News Who's Hiring remote tech radar starter.

Calls the Apify Hacker News Intel Actor (`potent_armadillo_rf6~hacker-news-intel-actor`)
via `run-sync-get-dataset-items`, filters posts by tech keywords and/or disclosed salary,
and exports normalized leads to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~hacker-news-intel-actor"
DEFAULT_KEYWORDS = ["Python", "TypeScript", "React", "Go", "Rust", "AI", "LLM", "Postgres"]
SALARY_RE = re.compile(
    r"(?:\$|USD|EUR|GBP)\s?\d{2,3}(?:,\d{3}|k)(?:\s*[-–to]+\s*(?:\$|USD|EUR|GBP)?\s?\d{2,3}(?:,\d{3}|k))?",
    re.I,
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


def _match_keywords(blob: str, keywords: list[str]) -> list[str]:
    matched: list[str] = []
    for kw in keywords:
        cleaned = kw.strip()
        if not cleaned:
            continue
        pattern = re.compile(rf"(?:^|[^a-z0-9_]){re.escape(cleaned)}(?:$|[^a-z0-9_])", re.I)
        if pattern.search(blob):
            matched.append(cleaned)
    return matched


def normalize_hiring_rows(
    raw_rows: list[dict[str, Any]],
    *,
    keywords: list[str],
    require_salary: bool,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    normalized: list[dict[str, Any]] = []

    for row in raw_rows:
        raw_text = str(row.get("text") or row.get("comment") or row.get("description") or row.get("body") or "")
        roles_raw = row.get("roles")
        role_fallback = ", ".join(str(r) for r in roles_raw) if isinstance(roles_raw, list) else ""
        role = str(row.get("role") or row.get("title") or role_fallback or "").strip()
        company = str(row.get("company") or row.get("author") or "Unknown Company").strip()
        tech_raw = row.get("techStack") if isinstance(row.get("techStack"), list) else row.get("technologies")
        tech_list = [str(t) for t in tech_raw] if isinstance(tech_raw, list) else []

        item_id = str(row.get("itemId") or row.get("id") or row.get("commentId") or f"{company}:{role}:{raw_text[:40]}")
        dedupe_key = f"hn:{item_id}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        blob = f"{company} {role} {' '.join(tech_list)} {raw_text}"
        matched_kws = _match_keywords(blob, keywords)

        salary_text = str(row.get("salary") or row.get("salaryText") or "").strip()
        if not salary_text and row.get("salaryMin") and row.get("salaryMax"):
            salary_text = f"${row['salaryMin']}-${row['salaryMax']}"
        if not salary_text:
            m = SALARY_RE.search(raw_text)
            if m:
                salary_text = m.group(0)
        has_salary = bool(salary_text)

        if keywords and not matched_kws and not has_salary:
            continue
        if require_salary and not has_salary:
            continue

        hn_id = row.get("id")
        hn_url = str(
            row.get("hnUrl")
            or row.get("commentUrl")
            or (f"https://news.ycombinator.com/item?id={hn_id}" if hn_id else "")
        ).strip()
        apply_url = str(row.get("applyUrl") or row.get("url") or hn_url).strip()

        normalized.append(
            {
                "dedupeKey": dedupe_key,
                "company": company,
                "role": role or "Software / Engineering Roles",
                "isRemote": bool(row.get("isRemote") if row.get("isRemote") is not None else row.get("remote", True)),
                "location": str(row.get("location") or "Remote").strip(),
                "salaryText": salary_text,
                "hasSalary": has_salary,
                "matchedKeywords": ", ".join(matched_kws),
                "applyUrl": apply_url,
                "hnUrl": hn_url,
                "postedAt": str(row.get("postedAt") or row.get("createdAt") or "").strip(),
                "excerpt": " ".join(raw_text.split())[:220],
            }
        )

    normalized.sort(
        key=lambda r: (1 if r["hasSalary"] else 0, len(r["matchedKeywords"].split(", ")) if r["matchedKeywords"] else 0),
        reverse=True,
    )
    return normalized


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "company",
        "role",
        "isRemote",
        "location",
        "salaryText",
        "hasSalary",
        "matchedKeywords",
        "applyUrl",
        "hnUrl",
        "postedAt",
        "excerpt",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch and filter Hacker News Who's Hiring remote leads via Apify."
    )
    parser.add_argument(
        "--mode",
        default="whoIsHiring",
        help="Hacker News Intel mode (default: whoIsHiring).",
    )
    parser.add_argument(
        "--all-locations",
        action="store_true",
        help="Set remoteOnly=false instead of filtering remote roles server-side.",
    )
    parser.add_argument(
        "--max-items",
        type=int,
        default=50,
        help="Max items requested from Apify (default: 50).",
    )
    parser.add_argument(
        "--keywords",
        nargs="*",
        default=DEFAULT_KEYWORDS,
        help="Tech keywords to match (default: Python TypeScript React Go Rust AI LLM Postgres).",
    )
    parser.add_argument(
        "--require-salary",
        action="store_true",
        help="Only export posts with an extracted or disclosed salary range.",
    )
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="hn_whos_hiring_leads.csv",
        help="Output file path (default: hn_whos_hiring_leads.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print exact Apify endpoint and JSON payload without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    endpoint = build_endpoint(args.timeout)
    payload = {
        "mode": args.mode,
        "remoteOnly": not args.all_locations,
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

    raw_rows = call_apify_sync(endpoint, payload, token, args.timeout)
    leads = normalize_hiring_rows(
        raw_rows,
        keywords=args.keywords or [],
        require_salary=bool(args.require_salary),
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "hn_whos_hiring_leads.csv":
        output_path = Path("hn_whos_hiring_leads.json")

    write_output(leads, output_path, args.format)
    print(f"Wrote {len(leads)} HN hiring leads (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
