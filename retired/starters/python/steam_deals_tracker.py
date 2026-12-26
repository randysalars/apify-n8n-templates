#!/usr/bin/env python3
"""RETIRED on December 26, 2026: the Apify Actor this script calls is being unpublished.

This script is kept for reference only. It stops with a notice unless you pass
--dry-run, which only prints the request it used to send.

Original description: Zero-dependency Steam deals & live player count tracker starter.

Calls the Apify Steam Games Intel Actor (`potent_armadillo_rf6~steam-games-intel-actor`)
via `run-sync-get-dataset-items`, filters for high-player discounted deals,
and exports normalized rows to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~steam-games-intel-actor"
DEFAULT_FEATURED_LISTS = ["specials", "top_sellers"]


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


def normalize_steam_deals(
    raw_rows: list[dict[str, Any]],
    *,
    min_discount_percent: int = 30,
    min_current_players: int = 1000,
    require_player_threshold: bool = True,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    deals: list[dict[str, Any]] = []

    for row in raw_rows:
        app_id_raw = row.get("appId")
        if isinstance(app_id_raw, bool) or not isinstance(app_id_raw, (int, float)):
            continue
        app_id = int(app_id_raw)
        if app_id <= 0:
            continue

        discount_percent = int(row.get("discountPercent") or 0)
        if discount_percent < min_discount_percent:
            continue

        players_raw = row.get("currentPlayers")
        current_players = (
            int(players_raw)
            if not isinstance(players_raw, bool) and isinstance(players_raw, (int, float))
            else None
        )
        if require_player_threshold and (current_players is None or current_players < min_current_players):
            continue

        dedupe_key = f"steam:{app_id}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        devs = row.get("developers") if isinstance(row.get("developers"), list) else []
        pubs = row.get("publishers") if isinstance(row.get("publishers"), list) else []
        genres = row.get("genres") if isinstance(row.get("genres"), list) else []
        platforms = row.get("platforms") if isinstance(row.get("platforms"), dict) else {}

        deals.append(
            {
                "dedupeKey": dedupe_key,
                "appId": app_id,
                "name": str(row.get("name") or "").strip(),
                "storeUrl": str(row.get("storeUrl") or f"https://store.steampowered.com/app/{app_id}/").strip(),
                "discountPercent": discount_percent,
                "initialPrice": row.get("initialPrice") if row.get("initialPrice") is not None else "",
                "finalPrice": row.get("finalPrice") if row.get("finalPrice") is not None else "",
                "currency": str(row.get("currency") or "").strip(),
                "priceFormatted": str(row.get("priceFormatted") or "").strip(),
                "currentPlayers": current_players if current_players is not None else "",
                "developers": ", ".join(str(d).strip() for d in devs if str(d).strip()),
                "publishers": ", ".join(str(p).strip() for p in pubs if str(p).strip()),
                "genres": ", ".join(str(g).strip() for g in genres if str(g).strip()),
                "metacriticScore": row.get("metacriticScore") if row.get("metacriticScore") is not None else "",
                "recommendationsTotal": (
                    row.get("recommendationsTotal") if row.get("recommendationsTotal") is not None else ""
                ),
                "windows": bool(platforms.get("windows")),
                "mac": bool(platforms.get("mac")),
                "linux": bool(platforms.get("linux")),
                "releaseDate": str(row.get("releaseDate") or "").strip(),
                "country": str(row.get("country") or "US").strip(),
                "source": str(row.get("source") or "").strip(),
            }
        )

    deals.sort(
        key=lambda d: (
            int(d["currentPlayers"]) if isinstance(d["currentPlayers"], int) else -1,
            int(d["discountPercent"]),
        ),
        reverse=True,
    )
    return deals


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "appId",
        "name",
        "storeUrl",
        "discountPercent",
        "initialPrice",
        "finalPrice",
        "currency",
        "priceFormatted",
        "currentPlayers",
        "developers",
        "publishers",
        "genres",
        "metacriticScore",
        "recommendationsTotal",
        "windows",
        "mac",
        "linux",
        "releaseDate",
        "country",
        "source",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Track discounted Steam games with live concurrent player counts via Apify."
    )
    parser.add_argument(
        "--featured-lists",
        nargs="*",
        default=DEFAULT_FEATURED_LISTS,
        help="Steam featured lists to scan (default: specials top_sellers).",
    )
    parser.add_argument(
        "--search-queries",
        nargs="*",
        default=[],
        help="Optional Steam Store search queries.",
    )
    parser.add_argument(
        "--app-ids",
        nargs="*",
        default=[],
        help="Optional specific Steam App IDs or store URLs.",
    )
    parser.add_argument("--country", default="US", help="2-letter Steam pricing country code (default: US).")
    parser.add_argument(
        "--min-discount",
        type=int,
        default=30,
        help="Minimum discountPercent (default: 30).",
    )
    parser.add_argument(
        "--min-players",
        type=int,
        default=1000,
        help="Minimum currentPlayers threshold (default: 1000).",
    )
    parser.add_argument(
        "--max-price-usd",
        type=float,
        default=0.0,
        help="Optional maximum finalPrice (0 = no cap).",
    )
    parser.add_argument(
        "--all-deals",
        action="store_true",
        help="Export all discounted games without filtering by --min-players.",
    )
    parser.add_argument("--max-items", type=int, default=50, help="Hard item cap (default: 50).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="steam_deals_tracked.csv",
        help="Output file path (default: steam_deals_tracked.csv).",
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
        "featuredLists": list(args.featured_lists),
        "searchQueries": list(args.search_queries),
        "appIds": list(args.app_ids),
        "country": args.country,
        "onlyDiscounted": True,
        "minDiscountPercent": args.min_discount,
        "maxPriceUsd": args.max_price_usd,
        "includePlayerCount": True,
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
    deals = normalize_steam_deals(
        raw_rows,
        min_discount_percent=args.min_discount,
        min_current_players=args.min_players,
        require_player_threshold=not args.all_deals,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "steam_deals_tracked.csv":
        output_path = Path("steam_deals_tracked.json")

    write_output(deals, output_path, args.format)
    print(f"Wrote {len(deals)} Steam deals (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
