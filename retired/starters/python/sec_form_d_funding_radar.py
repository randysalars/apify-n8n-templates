#!/usr/bin/env python3
"""RETIRED on December 26, 2026: the Apify Actor this script calls is being unpublished.

This script is kept for reference only. It stops with a notice unless you pass
--dry-run, which only prints the request it used to send.

Original description: Zero-dependency SEC Form D startup funding & private raises radar starter.

Calls the Apify SEC Form D Intel Actor (`potent_armadillo_rf6~sec-form-d-intel-actor`)
via `run-sync-get-dataset-items`, filters non-pooled Technology / Biotechnology / Health Care / SaaS
filings, sorts by totalAmountSold descending, and exports CRM-ready rows to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~sec-form-d-intel-actor"
DEFAULT_INDUSTRY_GROUPS = ["Technology", "Biotechnology", "Health Care"]

TARGET_INDUSTRY_RE = re.compile(
    r"\b(technology|biotechnology|health\s*care|healthcare|saas|software|computer|pharmaceutical|medical|telecommunications)\b",
    re.IGNORECASE,
)
SAAS_NAME_RE = re.compile(
    r"\b(saas|software|cloud|ai|labs|tech|bio|health|med|systems|data|robotics)\b",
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


def _to_number(value: Any) -> int | float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def _to_int(value: Any) -> int | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return int(value)


def normalize_form_d_rows(
    raw_rows: list[dict[str, Any]],
    *,
    exclude_pooled: bool = True,
    target_industries_only: bool = True,
    min_amount_sold_usd: float = 0.0,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    filings: list[dict[str, Any]] = []

    for row in raw_rows:
        is_pooled = bool(row.get("isPooledInvestmentFund"))
        if exclude_pooled and is_pooled:
            continue

        cik = str(row.get("cik") or "").strip()
        accession_number = str(row.get("accessionNumber") or "").strip()
        entity_name = str(row.get("entityName") or "").strip()
        industry_group = str(row.get("industryGroup") or "").strip()
        edgar_filing_url = str(row.get("edgarFilingUrl") or "").strip()

        if not entity_name:
            continue

        if target_industries_only:
            matched_industry = bool(TARGET_INDUSTRY_RE.search(industry_group))
            matched_saas_fallback = (
                (not industry_group or industry_group.lower() == "other")
                and bool(SAAS_NAME_RE.search(entity_name))
            )
            if not (matched_industry or matched_saas_fallback):
                continue

        total_amount_sold = _to_number(row.get("totalAmountSold"))
        if min_amount_sold_usd > 0 and (total_amount_sold is None or total_amount_sold < min_amount_sold_usd):
            continue

        raw_key = f"{cik}:{accession_number}" if (cik and accession_number) else (edgar_filing_url or entity_name)
        dedupe_key = f"sec:{raw_key}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        related_raw = row.get("relatedPersons")
        related_persons = [p for p in related_raw if isinstance(p, dict)] if isinstance(related_raw, list) else []
        lead_contact_name = str(row.get("leadContactName") or "").strip()
        if not lead_contact_name:
            for person in related_persons:
                full_name = str(person.get("fullName") or "").strip()
                if full_name:
                    lead_contact_name = full_name
                    break

        filings.append(
            {
                "dedupeKey": dedupe_key,
                "cik": cik,
                "accessionNumber": accession_number,
                "formType": str(row.get("formType") or "D").strip(),
                "filingDate": str(row.get("filingDate") or "").strip(),
                "entityName": entity_name,
                "industryGroup": industry_group,
                "stateOrCountry": str(row.get("stateOrCountry") or "").strip(),
                "totalOfferingAmount": _to_number(row.get("totalOfferingAmount")),
                "totalAmountSold": total_amount_sold,
                "totalNumberAlreadyInvested": _to_int(row.get("totalNumberAlreadyInvested")),
                "isPooledInvestmentFund": is_pooled,
                "leadContactName": lead_contact_name,
                "relatedPersons": related_persons,
                "edgarFilingUrl": edgar_filing_url,
            }
        )

    filings.sort(
        key=lambda r: (
            float(r["totalAmountSold"]) if isinstance(r["totalAmountSold"], (int, float)) else -1.0,
            float(r["totalOfferingAmount"]) if isinstance(r["totalOfferingAmount"], (int, float)) else -1.0,
        ),
        reverse=True,
    )
    return filings


def _format_related_persons_csv(persons: Any) -> str:
    if not isinstance(persons, list):
        return ""
    parts: list[str] = []
    for person in persons:
        if not isinstance(person, dict):
            continue
        name = str(person.get("fullName") or "").strip()
        rels = person.get("relationships")
        rel_str = "/".join(str(r).strip() for r in rels if str(r).strip()) if isinstance(rels, list) else ""
        if name:
            parts.append(f"{name} ({rel_str})" if rel_str else name)
    return "; ".join(parts)


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "cik",
        "accessionNumber",
        "formType",
        "filingDate",
        "entityName",
        "industryGroup",
        "stateOrCountry",
        "totalOfferingAmount",
        "totalAmountSold",
        "totalNumberAlreadyInvested",
        "isPooledInvestmentFund",
        "leadContactName",
        "relatedPersons",
        "edgarFilingUrl",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            csv_row["relatedPersons"] = _format_related_persons_csv(row.get("relatedPersons"))
            for num_key in ("totalOfferingAmount", "totalAmountSold", "totalNumberAlreadyInvested"):
                if csv_row.get(num_key) is None:
                    csv_row[num_key] = ""
            writer.writerow(csv_row)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Track SEC EDGAR Form D funded startups & executive leads via Apify."
    )
    parser.add_argument("--query", default="", help="Optional SEC EDGAR EFTS keyword query.")
    parser.add_argument("--ciks", nargs="*", default=[], help="Optional SEC CIK numbers to monitor directly.")
    parser.add_argument("--lookback-days", type=int, default=7, help="Rolling UTC lookback window (default: 7).")
    parser.add_argument("--start-date", default="", help="Optional UTC start date (YYYY-MM-DD).")
    parser.add_argument("--end-date", default="", help="Optional UTC end date (YYYY-MM-DD).")
    parser.add_argument(
        "--industry-groups",
        nargs="*",
        default=DEFAULT_INDUSTRY_GROUPS,
        help="Industry groups to filter server-side (default: Technology Biotechnology 'Health Care').",
    )
    parser.add_argument("--states", nargs="*", default=[], help="Optional 2-letter state/country codes.")
    parser.add_argument(
        "--min-amount-sold",
        type=float,
        default=250000.0,
        help="Minimum totalAmountSold in USD (default: 250000).",
    )
    parser.add_argument(
        "--min-offering-amount",
        type=float,
        default=0.0,
        help="Optional minimum totalOfferingAmount in USD (default: 0).",
    )
    parser.add_argument(
        "--include-pooled-funds",
        action="store_true",
        help="Include pooled investment funds instead of excluding them.",
    )
    parser.add_argument(
        "--no-amendments",
        action="store_true",
        help="Exclude Form D/A amendments (includeAmendments=false).",
    )
    parser.add_argument(
        "--all-filings",
        action="store_true",
        help="Export all returned filings without client-side Tech/Healthcare/SaaS filtering.",
    )
    parser.add_argument("--max-items", type=int, default=50, help="Hard item cap (default: 50).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="sec_form_d_funded_startups.csv",
        help="Output file path (default: sec_form_d_funded_startups.csv).",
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
        "query": args.query,
        "ciks": list(args.ciks),
        "startDate": args.start_date,
        "endDate": args.end_date,
        "lookbackDays": args.lookback_days,
        "includeAmendments": not args.no_amendments,
        "industryGroups": list(args.industry_groups),
        "states": list(args.states),
        "minAmountSoldUsd": args.min_amount_sold,
        "minOfferingAmountUsd": args.min_offering_amount,
        "excludePooledFunds": not args.include_pooled_funds,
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
    filings = normalize_form_d_rows(
        raw_rows,
        exclude_pooled=not args.include_pooled_funds,
        target_industries_only=not args.all_filings,
        min_amount_sold_usd=args.min_amount_sold if not args.all_filings else 0.0,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "sec_form_d_funded_startups.csv":
        output_path = Path("sec_form_d_funded_startups.json")

    write_output(filings, output_path, args.format)
    print(f"Wrote {len(filings)} Form D funded startups (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
