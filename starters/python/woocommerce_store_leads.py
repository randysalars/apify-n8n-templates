#!/usr/bin/env python3
"""Zero-dependency WooCommerce & WordPress store lead enrichment starter.

Calls the Apify WooCommerce Store Intel Actor (`potent_armadillo_rf6~woocommerce-store-intel-actor`)
via `run-sync-get-dataset-items` and writes qualified B2B leads to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~woocommerce-store-intel-actor"
DEFAULT_STORES = ["trufru.com", "www.brodo.com", "lunchconcept.com"]


def build_endpoint(timeout: int) -> str:
    return (
        f"https://api.apify.com/v2/acts/{ACTOR_API_ID}"
        f"/run-sync-get-dataset-items?timeout={timeout}"
    )


def load_stores(stores: list[str], input_file: str | None) -> list[str]:
    raw_items = list(stores)
    if input_file:
        text = Path(input_file).read_text(encoding="utf-8")
        for line in text.splitlines():
            cleaned = line.strip()
            if cleaned and not cleaned.startswith("#"):
                raw_items.append(cleaned)

    seen: set[str] = set()
    normalized: list[str] = []
    for item in raw_items or DEFAULT_STORES:
        domain = item.strip().removeprefix("https://").removeprefix("http://").split("/")[0].lower()
        if domain and domain not in seen:
            seen.add(domain)
            normalized.append(domain)
    return normalized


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


def normalize_lead_rows(
    rows: list[dict[str, Any]],
    *,
    qualified_only: bool,
) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    for row in rows:
        emails = row.get("emails") if isinstance(row.get("emails"), list) else []
        phones = row.get("phones") if isinstance(row.get("phones"), list) else []
        plugins = row.get("installedPlugins") if isinstance(row.get("installedPlugins"), list) else []
        socials = row.get("socialLinks") if isinstance(row.get("socialLinks"), dict) else {}

        is_woo = bool(row.get("isWooCommerce"))
        has_contact_or_social = bool(emails or socials)
        if qualified_only and not (is_woo and has_contact_or_social):
            continue

        normalized.append(
            {
                "domain": row.get("domain", ""),
                "brandName": row.get("brandName", ""),
                "isWordPress": bool(row.get("isWordPress")),
                "isWooCommerce": is_woo,
                "themeName": row.get("themeName") or "",
                "primaryEmail": emails[0] if emails else "",
                "allEmails": ", ".join(str(e) for e in emails),
                "primaryPhone": phones[0] if phones else "",
                "installedPlugins": ", ".join(str(p) for p in plugins),
                "estimatedProductCount": row.get("estimatedProductCount") if row.get("estimatedProductCount") is not None else "",
                "estimatedCategoryCount": row.get("estimatedCategoryCount") if row.get("estimatedCategoryCount") is not None else "",
                "currency": row.get("currency") or "",
                "instagram": socials.get("instagram", ""),
                "tiktok": socials.get("tiktok", ""),
                "facebook": socials.get("facebook", ""),
                "linkedin": socials.get("linkedin", ""),
                "contactPageUrl": row.get("contactPageUrl") or "",
                "wpJsonStatus": row.get("wpJsonStatus") or "",
            }
        )
    return normalized


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "domain",
        "brandName",
        "isWordPress",
        "isWooCommerce",
        "themeName",
        "primaryEmail",
        "allEmails",
        "primaryPhone",
        "installedPlugins",
        "estimatedProductCount",
        "estimatedCategoryCount",
        "currency",
        "instagram",
        "tiktok",
        "facebook",
        "linkedin",
        "contactPageUrl",
        "wpJsonStatus",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Enrich WooCommerce & WordPress domains with contacts, theme, plugins, and catalog size via Apify."
    )
    parser.add_argument(
        "--stores",
        nargs="+",
        default=[],
        help="Store domains or URLs (defaults to sample WooCommerce stores if omitted).",
    )
    parser.add_argument(
        "--input-file",
        help="Optional path to a newline-delimited file of store domains.",
    )
    parser.add_argument(
        "--include-non-woocommerce",
        action="store_true",
        help="Set onlyWooCommerce=false instead of skipping non-WooCommerce sites server-side.",
    )
    parser.add_argument(
        "--all-rows",
        action="store_true",
        help="Write all returned stores instead of filtering for emails or social links.",
    )
    parser.add_argument(
        "--check-store-api",
        action="store_true",
        help="Force /wp-json/wc/store/v1/products sampling.",
    )
    parser.add_argument(
        "--no-wp-json",
        action="store_true",
        help="Skip probing /wp-json/ WordPress REST index.",
    )
    parser.add_argument("--timeout", type=int, default=120, help="Sync run timeout in seconds.")
    parser.add_argument(
        "--format",
        choices=("csv", "json"),
        default="csv",
        help="Output file format (default: csv).",
    )
    parser.add_argument(
        "--output",
        default="woocommerce_enriched_leads.csv",
        help="Output file path (default: woocommerce_enriched_leads.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the exact Apify endpoint and JSON payload without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    stores = load_stores(args.stores, args.input_file)
    endpoint = build_endpoint(args.timeout)
    payload = {
        "stores": stores,
        "checkContactPages": True,
        "checkSitemap": True,
        "checkWpJson": not args.no_wp_json,
        "checkStoreApiProducts": bool(args.check_store_api),
        "onlyWooCommerce": not args.include_non_woocommerce,
        "maxConcurrency": 4,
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
    lead_rows = normalize_lead_rows(raw_rows, qualified_only=not args.all_rows)

    output_path = Path(args.output)
    if args.format == "json" and args.output == "woocommerce_enriched_leads.csv":
        output_path = Path("woocommerce_enriched_leads.json")

    write_output(lead_rows, output_path, args.format)
    print(f"Wrote {len(lead_rows)} leads (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
