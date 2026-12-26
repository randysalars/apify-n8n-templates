#!/usr/bin/env python3
"""Zero-dependency US Federal contracts & GovCon awards radar starter.

Calls the Apify Federal Contract Awards & Expiring Contracts Actor
(`potent_armadillo_rf6~federal-contracts-expiring-awards`, in its `awards` mode)
via `run-sync-get-dataset-items`, deduplicates and sorts awards by `awardAmount` descending,
and exports CRM-ready GovCon leads to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~federal-contracts-expiring-awards"
DEFAULT_KEYWORDS = ["cloud", "cybersecurity", "ai", "software"]
DEFAULT_AWARD_TYPE_CODES = ["A", "B", "C", "D"]
DEFAULT_NAICS_CODES = ["541511", "541512", "541519"]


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


def _to_number(value: Any) -> int | float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return round(float(value), 2) if isinstance(value, float) else value


def normalize_govcon_award_rows(
    raw_rows: list[dict[str, Any]],
    *,
    min_award_amount_usd: float = 0.0,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    awards: list[dict[str, Any]] = []

    for row in raw_rows:
        award_id = str(row.get("awardId") or "").strip()
        recipient_name = str(row.get("recipientName") or "").strip()
        generated_internal_id = str(row.get("generatedInternalId") or "").strip()
        if not award_id and not generated_internal_id:
            continue
        if not recipient_name:
            continue

        award_amount = _to_number(row.get("awardAmount"))
        if min_award_amount_usd > 0 and (award_amount is None or award_amount < min_award_amount_usd):
            continue

        raw_key = generated_internal_id or award_id
        dedupe_key = f"govcon:{raw_key}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        awards.append(
            {
                "dedupeKey": dedupe_key,
                "awardId": award_id,
                "recipientName": recipient_name,
                "recipientUei": str(row.get("recipientUei") or "").strip(),
                "awardAmount": award_amount,
                "awardingAgency": str(row.get("awardingAgency") or "").strip(),
                "awardingSubAgency": str(row.get("awardingSubAgency") or "").strip(),
                "contractAwardType": str(row.get("contractAwardType") or "").strip(),
                "startDate": str(row.get("startDate") or "").strip(),
                "endDate": str(row.get("endDate") or "").strip(),
                "placeOfPerformanceState": str(row.get("placeOfPerformanceState") or "").strip(),
                "naicsCode": str(row.get("naicsCode") or "").strip(),
                "pscCode": str(row.get("pscCode") or "").strip(),
                "description": " ".join(str(row.get("description") or "").split()),
                "usaspendingUrl": str(row.get("usaspendingUrl") or "").strip(),
                "generatedInternalId": generated_internal_id,
            }
        )

    awards.sort(
        key=lambda r: float(r["awardAmount"]) if isinstance(r["awardAmount"], (int, float)) else -1.0,
        reverse=True,
    )
    return awards


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "awardId",
        "recipientName",
        "recipientUei",
        "awardAmount",
        "awardingAgency",
        "awardingSubAgency",
        "contractAwardType",
        "startDate",
        "endDate",
        "placeOfPerformanceState",
        "naicsCode",
        "pscCode",
        "description",
        "usaspendingUrl",
        "generatedInternalId",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            if csv_row.get("awardAmount") is None:
                csv_row["awardAmount"] = ""
            writer.writerow(csv_row)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Track US Federal contract awards & GovCon recipient leads via Apify."
    )
    parser.add_argument(
        "--keywords",
        nargs="*",
        default=DEFAULT_KEYWORDS,
        help="Contract description keywords (default: cloud cybersecurity ai software).",
    )
    parser.add_argument(
        "--award-type-codes",
        nargs="*",
        default=DEFAULT_AWARD_TYPE_CODES,
        help="USASpending award type codes (default: A B C D).",
    )
    parser.add_argument("--agencies", nargs="*", default=[], help="Optional awarding agency names.")
    parser.add_argument(
        "--naics-codes",
        nargs="*",
        default=DEFAULT_NAICS_CODES,
        help="NAICS industry codes (default: 541511 541512 541519).",
    )
    parser.add_argument("--recipient-names", nargs="*", default=[], help="Optional contractor recipient names.")
    parser.add_argument("--start-date", default="", help="Optional start date (YYYY-MM-DD).")
    parser.add_argument("--end-date", default="", help="Optional end date (YYYY-MM-DD).")
    parser.add_argument("--lookback-days", type=int, default=14, help="Rolling lookback window (default: 14).")
    parser.add_argument(
        "--min-award-amount",
        type=float,
        default=100000.0,
        help="Minimum contract award amount in USD (default: 100000).",
    )
    parser.add_argument(
        "--max-award-amount",
        type=float,
        default=None,
        help="Optional maximum contract award amount in USD.",
    )
    parser.add_argument("--states", nargs="*", default=[], help="Optional 2-letter place-of-performance states.")
    parser.add_argument(
        "--no-award-details",
        action="store_true",
        help="Skip per-award detail enrichment (includeAwardDetails=false).",
    )
    parser.add_argument("--sort", default="Award Amount", help="USASpending sort field (default: 'Award Amount').")
    parser.add_argument("--order", choices=("desc", "asc"), default="desc", help="Sort direction (default: desc).")
    parser.add_argument(
        "--all-awards",
        action="store_true",
        help="Export all returned awards without client-side minAwardAmountUsd filtering.",
    )
    parser.add_argument("--max-items", type=int, default=50, help="Hard item cap (default: 50).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="usaspending_govcon_awards.csv",
        help="Output file path (default: usaspending_govcon_awards.csv).",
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
        "mode": "awards",
        "keywords": list(args.keywords),
        "awardTypeCodes": list(args.award_type_codes),
        "agencies": list(args.agencies),
        "naicsCodes": list(args.naics_codes),
        "recipientNames": list(args.recipient_names),
        "startDate": args.start_date,
        "endDate": args.end_date,
        "lookbackDays": args.lookback_days,
        "minAwardAmountUsd": args.min_award_amount,
        "states": list(args.states),
        "includeAwardDetails": not args.no_award_details,
        "sort": args.sort,
        "order": args.order,
        "maxItems": args.max_items,
    }
    if args.max_award_amount is not None:
        payload["maxAwardAmountUsd"] = args.max_award_amount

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
    awards = normalize_govcon_award_rows(
        raw_rows,
        min_award_amount_usd=0.0 if args.all_awards else args.min_award_amount,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "usaspending_govcon_awards.csv":
        output_path = Path("usaspending_govcon_awards.json")

    write_output(awards, output_path, args.format)
    print(f"Wrote {len(awards)} GovCon contract awards (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
