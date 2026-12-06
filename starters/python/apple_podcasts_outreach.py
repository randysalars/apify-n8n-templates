#!/usr/bin/env python3
"""Zero-dependency Apple Podcasts host outreach email extractor starter.

Calls the Apify Apple Podcasts Intel Actor (`potent_armadillo_rf6~apple-podcasts-intel-actor`)
via `run-sync-get-dataset-items`, filters for `show` rows with non-empty RSS `ownerEmail`,
and exports CRM-ready podcast outreach rows to CSV or JSON.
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


ACTOR_API_ID = "potent_armadillo_rf6~apple-podcasts-intel-actor"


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


def normalize_podcast_outreach_rows(
    raw_rows: list[dict[str, Any]],
    *,
    require_email: bool = True,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    shows: list[dict[str, Any]] = []

    for row in raw_rows:
        if row.get("recordType") != "show":
            continue

        owner_email = str(row.get("ownerEmail") or "").strip()
        if require_email and not owner_email:
            continue

        podcast_id = str(row.get("podcastId") or "").strip()
        feed_url = str(row.get("feedUrl") or "").strip()
        title = str(row.get("title") or "").strip()
        raw_key = podcast_id or feed_url or title
        dedupe_key = f"pod:{raw_key}"
        if not raw_key or dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        genres_raw = row.get("genres")
        genres_list = [str(g).strip() for g in genres_raw if str(g).strip()] if isinstance(genres_raw, list) else []
        track_count = row.get("trackCount")
        chart_rank = row.get("chartRank")

        shows.append(
            {
                "dedupeKey": dedupe_key,
                "podcastId": podcast_id,
                "title": title,
                "artistName": str(row.get("artistName") or "").strip(),
                "ownerName": str(row.get("ownerName") or row.get("artistName") or "").strip(),
                "ownerEmail": owner_email,
                "primaryGenre": str(row.get("primaryGenre") or (genres_list[0] if genres_list else "")).strip(),
                "genres": ", ".join(genres_list),
                "trackCount": int(track_count) if isinstance(track_count, (int, float)) else "",
                "chartRank": int(chart_rank) if isinstance(chart_rank, (int, float)) else "",
                "country": str(row.get("country") or "us").strip(),
                "language": str(row.get("language") or "").strip(),
                "websiteUrl": str(row.get("websiteUrl") or "").strip(),
                "feedUrl": feed_url,
                "collectionViewUrl": str(row.get("collectionViewUrl") or "").strip(),
                "source": str(row.get("source") or "").strip(),
            }
        )

    shows.sort(
        key=lambda r: (
            int(r["chartRank"]) if isinstance(r["chartRank"], int) else sys.maxsize,
            -(int(r["trackCount"]) if isinstance(r["trackCount"], int) else 0),
        )
    )
    return shows


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "dedupeKey",
        "podcastId",
        "title",
        "artistName",
        "ownerName",
        "ownerEmail",
        "primaryGenre",
        "genres",
        "trackCount",
        "chartRank",
        "country",
        "language",
        "websiteUrl",
        "feedUrl",
        "collectionViewUrl",
        "source",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract Apple Podcasts shows with RSS host outreach emails via Apify."
    )
    parser.add_argument(
        "--podcast-ids",
        nargs="*",
        default=[],
        help="Optional Apple Podcast IDs or URLs.",
    )
    parser.add_argument(
        "--search-queries",
        nargs="*",
        default=[],
        help="Optional Apple Podcasts search queries.",
    )
    parser.add_argument(
        "--feed-urls",
        nargs="*",
        default=[],
        help="Optional direct RSS feed URLs.",
    )
    parser.add_argument(
        "--no-top-charts",
        action="store_true",
        help="Disable Apple Top Charts discovery (includeTopCharts=false).",
    )
    parser.add_argument("--country", default="us", help="Two-letter country code (default: us).")
    parser.add_argument(
        "--top-charts-limit",
        type=int,
        default=25,
        help="Max shows from Apple Top Charts (default: 25).",
    )
    parser.add_argument(
        "--include-episodes",
        action="store_true",
        help="Also collect RSS episodes (default: false to keep outreach runs focused on shows).",
    )
    parser.add_argument(
        "--all-shows",
        action="store_true",
        help="Export all shows even if ownerEmail is empty.",
    )
    parser.add_argument("--max-items", type=int, default=100, help="Hard item cap (default: 100).")
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="apple_podcasts_outreach.csv",
        help="Output file path (default: apple_podcasts_outreach.csv).",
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
        "podcastIds": list(args.podcast_ids),
        "searchQueries": list(args.search_queries),
        "feedUrls": list(args.feed_urls),
        "includeTopCharts": not args.no_top_charts,
        "country": args.country,
        "topChartsLimit": args.top_charts_limit,
        "includeRssDetails": True,
        "includeEpisodes": bool(args.include_episodes),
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
    shows = normalize_podcast_outreach_rows(raw_rows, require_email=not args.all_shows)

    output_path = Path(args.output)
    if args.format == "json" and args.output == "apple_podcasts_outreach.csv":
        output_path = Path("apple_podcasts_outreach.json")

    write_output(shows, output_path, args.format)
    print(f"Wrote {len(shows)} podcast outreach rows (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
