#!/usr/bin/env python3
"""Zero-dependency iOS + Android 1-2 star competitor review pain-point miner.

Calls both Apify mobile intelligence Actors:
- `potent_armadillo_rf6~app-store-intel-actor` (Apple App Store)
- `potent_armadillo_rf6~google-play-intel-actor` (Google Play Store)
with `reviewsOnly: true` and `maxRating: 2`, then categorizes top pain points to CSV or JSON.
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


IOS_ACTOR_ID = "potent_armadillo_rf6~app-store-intel-actor"
ANDROID_ACTOR_ID = "potent_armadillo_rf6~google-play-intel-actor"

DEFAULT_IOS_APPS = ["389801252", "6448311069"]
DEFAULT_ANDROID_APPS = ["com.whatsapp", "com.openai.chatgpt"]

THEME_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Crashes & Stability", re.compile(r"\b(crash|freeze|froze|stuck|black screen|bug|broken|glitch)\b", re.I)),
    ("Auth & Login Friction", re.compile(r"\b(login|log in|sign in|password|otp|2fa|locked out|account)\b", re.I)),
    ("Pricing & Billing", re.compile(r"\b(price|pricing|subscription|cancel|refund|charge|paywall|expensive|scam)\b", re.I)),
    ("Performance & Battery", re.compile(r"\b(slow|lag|battery|drain|loading|timeout|latency)\b", re.I)),
    ("Support & Moderation", re.compile(r"\b(support|customer service|ban|banned|response|ignored|ticket)\b", re.I)),
)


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


def normalize_reviews(raw_rows: list[dict[str, Any]], *, platform: str) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    seen: set[str] = set()

    for row in raw_rows:
        content = " ".join(str(row.get("content") or "").split()).strip()
        if not content:
            continue
        app_id = str(row.get("appId") or "")
        review_id = str(row.get("reviewId") or content[:40])
        dedupe_key = f"{platform}:{app_id}:{review_id}"
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)

        title = str(row.get("title") or "").strip()
        blob = f"{title} {content}"
        themes = [name for name, pat in THEME_RULES if pat.search(blob)]

        normalized.append(
            {
                "platform": platform,
                "country": str(row.get("country") or ""),
                "appId": app_id,
                "appName": str(row.get("appName") or app_id),
                "rating": row.get("rating", ""),
                "title": title,
                "content": content,
                "themes": ", ".join(themes),
                "version": str(row.get("version") or row.get("appVersion") or ""),
                "author": str(row.get("author") or ""),
                "date": str(row.get("updatedAt") or row.get("createdAt") or ""),
                "reviewUrl": str(row.get("reviewUrl") or ""),
            }
        )
    return normalized


def write_output(rows: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        output_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        return

    fieldnames = [
        "platform",
        "country",
        "appId",
        "appName",
        "rating",
        "title",
        "content",
        "themes",
        "version",
        "author",
        "date",
        "reviewUrl",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Mine 1-2 star iOS and Android competitor app reviews via Apify."
    )
    parser.add_argument(
        "--ios-apps",
        nargs="*",
        default=None,
        help="Apple App Store numeric IDs, bundle IDs, or URLs.",
    )
    parser.add_argument(
        "--android-apps",
        nargs="*",
        default=None,
        help="Google Play package IDs or URLs.",
    )
    parser.add_argument(
        "--countries",
        nargs="+",
        default=["us"],
        help="Two-letter storefront country codes (default: us).",
    )
    parser.add_argument("--max-rating", type=int, default=2, help="Maximum star rating (default: 2).")
    parser.add_argument("--max-reviews", type=int, default=50, help="Max reviews per app (default: 50).")
    parser.add_argument(
        "--keywords",
        nargs="*",
        default=[],
        help="Optional review filter keywords passed server-side to Apify.",
    )
    parser.add_argument("--timeout", type=int, default=180, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="competitor_1star_painpoints.csv",
        help="Output file path (default: competitor_1star_painpoints.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print exact Apify endpoints and JSON payloads without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    use_defaults = args.ios_apps is None and args.android_apps is None
    ios_apps = DEFAULT_IOS_APPS if use_defaults else (args.ios_apps or [])
    android_apps = DEFAULT_ANDROID_APPS if use_defaults else (args.android_apps or [])

    calls: list[dict[str, Any]] = []
    if ios_apps:
        calls.append(
            {
                "platform": "iOS",
                "actor": IOS_ACTOR_ID,
                "endpoint": build_endpoint(IOS_ACTOR_ID, args.timeout),
                "payload": {
                    "apps": ios_apps,
                    "countries": args.countries,
                    "reviewsOnly": True,
                    "minRating": 1,
                    "maxRating": args.max_rating,
                    "maxReviewsPerApp": args.max_reviews,
                    "reviewSort": "mostrecent",
                    "reviewKeywords": args.keywords,
                },
            }
        )
    if android_apps:
        calls.append(
            {
                "platform": "Android",
                "actor": ANDROID_ACTOR_ID,
                "endpoint": build_endpoint(ANDROID_ACTOR_ID, args.timeout),
                "payload": {
                    "apps": android_apps,
                    "countries": args.countries,
                    "language": "en",
                    "reviewsOnly": True,
                    "minRating": 1,
                    "maxRating": args.max_rating,
                    "maxReviewsPerApp": args.max_reviews,
                    "reviewSort": "newest",
                    "reviewKeywords": args.keywords,
                },
            }
        )

    if not calls:
        print("Error: Provide at least one --ios-apps or --android-apps target.", file=sys.stderr)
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

    all_rows: list[dict[str, Any]] = []
    for call in calls:
        raw_rows = call_apify_sync(call["endpoint"], call["payload"], token, args.timeout)
        all_rows.extend(normalize_reviews(raw_rows, platform=call["platform"]))

    all_rows.sort(key=lambda r: (int(r["rating"] or 5), r["date"]), reverse=False)

    output_path = Path(args.output)
    if args.format == "json" and args.output == "competitor_1star_painpoints.csv":
        output_path = Path("competitor_1star_painpoints.json")

    write_output(all_rows, output_path, args.format)
    print(f"Wrote {len(all_rows)} pain-point reviews to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
