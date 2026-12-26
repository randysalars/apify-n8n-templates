#!/usr/bin/env python3
"""RETIRED on December 26, 2026: the Apify Actor this script calls is being unpublished.

This script is kept for reference only. It stops with a notice unless you pass
--dry-run, which only prints the request it used to send.

Original description: Zero-dependency Hacker News Who's Hiring remote tech radar starter.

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
        # `whoIsHiring` rows put the parent "Ask HN: Who is hiring?..." in `title`, and the job header in `headerLine`.
        role = str(row.get("headerLine") or row.get("role") or role_fallback or row.get("title") or "").strip()
        company = str(row.get("company") or row.get("author") or "Unknown Company").strip()

        tech_raw = row.get("techKeywords")
        if not isinstance(tech_raw, list):
            tech_raw = row.get("techStack") if isinstance(row.get("techStack"), list) else row.get("technologies")
        tech_list = [str(t).strip() for t in tech_raw if str(t).strip()] if isinstance(tech_raw, list) else []
        tech_lower = {t.lower() for t in tech_list}

        locations_raw = row.get("locations")
        locations_list = (
            [str(loc).strip() for loc in locations_raw if str(loc).strip()]
            if isinstance(locations_raw, list)
            else []
        )
        apply_urls_raw = row.get("applyUrls")
        apply_urls_list = (
            [str(u).strip() for u in apply_urls_raw if str(u).strip()]
            if isinstance(apply_urls_raw, list)
            else []
        )
        emails_raw = row.get("contactEmails")
        emails_list = (
            [str(e).strip() for e in emails_raw if str(e).strip()]
            if isinstance(emails_raw, list)
            else []
        )

        item_id = str(
            row.get("objectID")
            or row.get("itemId")
            or row.get("id")
            or row.get("commentId")
            or f"{company}:{role}:{raw_text[:40]}"
        ).strip()
        dedupe_key = f"hn:{item_id}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        blob = f"{company} {role} {' '.join(tech_list)} {raw_text}"
        matched_kws = [
            kw
            for kw in keywords
            if kw.strip() and (kw.strip().lower() in tech_lower or _match_keywords(blob, [kw]))
        ]

        salary_text = str(row.get("salaryText") or row.get("salary") or "").strip()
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

        hn_id = row.get("objectID") or row.get("id") or row.get("itemId")
        hn_url = str(
            row.get("hnUrl")
            or row.get("commentUrl")
            or (f"https://news.ycombinator.com/item?id={hn_id}" if hn_id else "")
        ).strip()
        apply_url = str(
            (apply_urls_list[0] if apply_urls_list else "")
            or row.get("applyUrl")
            or row.get("url")
            or hn_url
        ).strip()
        is_remote = bool(row.get("isRemote") if row.get("isRemote") is not None else row.get("remote", True))
        location = ", ".join(locations_list) if locations_list else str(row.get("location") or ("Remote" if is_remote else "")).strip()

        normalized.append(
            {
                "dedupeKey": dedupe_key,
                "objectID": item_id,
                "company": company,
                "role": role or "Software / Engineering Roles",
                "isRemote": is_remote,
                "location": location,
                "salaryText": salary_text,
                "hasSalary": has_salary,
                "matchedKeywords": ", ".join(matched_kws),
                "applyUrl": apply_url,
                "contactEmails": ", ".join(emails_list),
                "hnUrl": hn_url,
                "postedAt": str(row.get("createdAt") or row.get("postedAt") or "").strip(),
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
        "objectID",
        "company",
        "role",
        "isRemote",
        "location",
        "salaryText",
        "hasSalary",
        "matchedKeywords",
        "applyUrl",
        "contactEmails",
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
    if not args.dry_run:
        print(
            "This starter is retired: the Apify Actor it calls is being unpublished. "
            "See retired/README.md.",
            file=sys.stderr,
        )
        return 2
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
