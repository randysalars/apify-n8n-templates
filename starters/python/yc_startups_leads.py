#!/usr/bin/env python3
"""Zero-dependency Y Combinator startups & hiring directory leads starter.

Calls the Apify Y Combinator Companies Scraper Actor (`potent_armadillo_rf6~yc-companies-scraper`)
via `run-sync-get-dataset-items`, filters hiring startups, sorts by `topCompany` and
`teamSize` descending, and exports CRM-ready rows to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~yc-companies-scraper"
DEFAULT_INDUSTRIES = ["B2B"]
DEFAULT_STATUSES = ["Active"]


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


def _to_int(value: Any) -> int | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return int(value)


def normalize_yc_company_rows(
    raw_rows: list[dict[str, Any]],
    *,
    hiring_only: bool = True,
    exclude_nonprofits: bool = True,
    min_team_size: int = 0,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    companies: list[dict[str, Any]] = []

    for row in raw_rows:
        name = str(row.get("name") or "").strip()
        if not name:
            continue

        is_hiring = row.get("isHiring") is True
        if hiring_only and not is_hiring:
            continue

        nonprofit = row.get("nonprofit") is True
        if exclude_nonprofits and nonprofit:
            continue

        team_size = _to_int(row.get("teamSize"))
        if min_team_size > 0 and (team_size is None or team_size < min_team_size):
            continue

        batch = str(row.get("batch") or "").strip()
        yc_url = str(row.get("ycUrl") or "").strip()
        raw_key = yc_url or f"{name}:{batch}"
        dedupe_key = f"yc:{raw_key.lower()}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        tags_raw = row.get("tags")
        tags = [str(t).strip() for t in tags_raw if str(t).strip()] if isinstance(tags_raw, list) else []

        launched_raw = row.get("launchedAt")
        launched_at = "" if launched_raw is None else (
            int(launched_raw) if isinstance(launched_raw, (int, float)) and not isinstance(launched_raw, bool)
            else str(launched_raw).strip()
        )

        companies.append(
            {
                "dedupeKey": dedupe_key,
                "name": name,
                "batch": batch,
                "status": str(row.get("status") or "").strip(),
                "stage": str(row.get("stage") or "").strip(),
                "isHiring": is_hiring,
                "teamSize": team_size,
                "industry": str(row.get("industry") or "").strip(),
                "subindustry": str(row.get("subindustry") or "").strip(),
                "oneLiner": " ".join(str(row.get("oneLiner") or "").split()),
                "allLocations": str(row.get("allLocations") or "").strip(),
                "website": str(row.get("website") or "").strip(),
                "ycUrl": yc_url,
                "topCompany": row.get("topCompany") is True,
                "nonprofit": nonprofit,
                "launchedAt": launched_at,
                "tags": tags,
            }
        )

    companies.sort(
        key=lambda r: (
            1 if r["topCompany"] else 0,
            r["teamSize"] if isinstance(r["teamSize"], int) else -1,
        ),
        reverse=True,
    )
    return companies


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "name",
        "batch",
        "status",
        "stage",
        "isHiring",
        "teamSize",
        "industry",
        "subindustry",
        "oneLiner",
        "allLocations",
        "website",
        "ycUrl",
        "topCompany",
        "nonprofit",
        "launchedAt",
        "tags",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            tags = row.get("tags")
            csv_row["tags"] = ", ".join(str(t) for t in tags) if isinstance(tags, list) else str(tags or "")
            if csv_row.get("teamSize") is None:
                csv_row["teamSize"] = ""
            writer.writerow(csv_row)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Discover Y Combinator hiring startups and export CRM-ready leads via Apify."
    )
    parser.add_argument("--batches", nargs="*", default=[], help="Optional YC batches (e.g. W25 S25 F24).")
    parser.add_argument(
        "--industries",
        nargs="*",
        default=DEFAULT_INDUSTRIES,
        help="YC industries to filter server-side (default: B2B).",
    )
    parser.add_argument("--keywords", nargs="*", default=[], help="Optional search keywords.")
    parser.add_argument("--regions", nargs="*", default=[], help="Optional geographic regions.")
    parser.add_argument(
        "--statuses",
        nargs="*",
        default=DEFAULT_STATUSES,
        help="YC company statuses (default: Active).",
    )
    parser.add_argument(
        "--include-non-hiring",
        action="store_true",
        help="Include non-hiring YC companies (sets dataset=all and onlyHiring=false).",
    )
    parser.add_argument(
        "--include-nonprofits",
        action="store_true",
        help="Include nonprofit YC organizations instead of filtering them out.",
    )
    parser.add_argument("--min-team-size", type=int, default=5, help="Minimum team size (default: 5).")
    parser.add_argument("--max-team-size", type=int, default=250, help="Maximum team size (default: 250).")
    parser.add_argument("--max-items", type=int, default=50, help="Hard item cap (default: 50).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="yc_startups_leads.csv",
        help="Output file path (default: yc_startups_leads.csv).",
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
    payload: dict[str, Any] = {
        "dataset": "all" if args.include_non_hiring else "hiring",
        "batches": list(args.batches),
        "industries": list(args.industries),
        "keywords": list(args.keywords),
        "regions": list(args.regions),
        "statuses": list(args.statuses),
        "onlyHiring": not args.include_non_hiring,
        "minTeamSize": args.min_team_size,
        "maxTeamSize": args.max_team_size,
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
    companies = normalize_yc_company_rows(
        raw_rows,
        hiring_only=not args.include_non_hiring,
        exclude_nonprofits=not args.include_nonprofits,
        min_team_size=args.min_team_size,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "yc_startups_leads.csv":
        output_path = Path("yc_startups_leads.json")

    write_output(companies, output_path, args.format)
    print(f"Wrote {len(companies)} YC hiring startups (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
