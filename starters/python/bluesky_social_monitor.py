#!/usr/bin/env python3
"""Zero-dependency Bluesky social brand & bio email monitor starter.

Calls the Apify Bluesky Social Intel Actor (`potent_armadillo_rf6~bluesky-social-intel-actor`)
via `run-sync-get-dataset-items`, filters for high-engagement posts and profile bio emails,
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


ACTOR_API_ID = "potent_armadillo_rf6~bluesky-social-intel-actor"
DEFAULT_HANDLES = ["bsky.app", "safety.bsky.app"]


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


def normalize_bluesky_rows(
    raw_rows: list[dict[str, Any]],
    *,
    min_likes: int,
    qualified_only: bool = True,
) -> list[dict[str, Any]]:
    seen: set[str] = set()
    normalized: list[dict[str, Any]] = []

    for row in raw_rows:
        record_type = str(row.get("recordType") or "").strip()
        emails_raw = row.get("extractedEmails")
        emails = [str(e).strip() for e in emails_raw if str(e).strip()] if isinstance(emails_raw, list) else []
        links_raw = row.get("extractedLinks")
        links = [str(u).strip() for u in links_raw if str(u).strip()] if isinstance(links_raw, list) else []
        hashtags_raw = row.get("hashtags")
        hashtags = [str(h).strip() for h in hashtags_raw if str(h).strip()] if isinstance(hashtags_raw, list) else []

        if record_type == "post":
            likes = int(row.get("likeCount") or 0)
            if qualified_only and likes < min_likes:
                continue
            item_id = str(row.get("uri") or row.get("cid") or row.get("postUrl") or "").strip()
            dedupe_key = f"bsky:post:{item_id}"
            if not item_id or dedupe_key in seen:
                continue
            seen.add(dedupe_key)

            normalized.append(
                {
                    "dedupeKey": dedupe_key,
                    "recordType": "post",
                    "handle": str(row.get("authorHandle") or "").strip(),
                    "displayName": str(row.get("authorDisplayName") or row.get("authorHandle") or "").strip(),
                    "url": str(row.get("postUrl") or "").strip(),
                    "likeCount": likes,
                    "repostCount": int(row.get("repostCount") or 0),
                    "replyCount": int(row.get("replyCount") or 0),
                    "quoteCount": int(row.get("quoteCount") or 0),
                    "followersCount": 0,
                    "verified": False,
                    "contactEmails": "",
                    "extractedLinks": "",
                    "hashtags": ", ".join(hashtags),
                    "externalUrl": str(row.get("externalUrl") or "").strip(),
                    "hasMedia": bool(row.get("hasMedia")),
                    "text": " ".join(str(row.get("text") or "").split()),
                    "createdAt": str(row.get("createdAt") or "").strip(),
                    "source": str(row.get("source") or "").strip(),
                }
            )
        elif record_type == "profile":
            if qualified_only and not emails:
                continue
            item_id = str(row.get("did") or row.get("handle") or row.get("profileUrl") or "").strip()
            dedupe_key = f"bsky:profile:{item_id}"
            if not item_id or dedupe_key in seen:
                continue
            seen.add(dedupe_key)

            normalized.append(
                {
                    "dedupeKey": dedupe_key,
                    "recordType": "profile",
                    "handle": str(row.get("handle") or "").strip(),
                    "displayName": str(row.get("displayName") or row.get("handle") or "").strip(),
                    "url": str(row.get("profileUrl") or "").strip(),
                    "likeCount": 0,
                    "repostCount": 0,
                    "replyCount": 0,
                    "quoteCount": 0,
                    "followersCount": int(row.get("followersCount") or 0),
                    "verified": bool(row.get("verified")),
                    "contactEmails": ", ".join(emails),
                    "extractedLinks": ", ".join(links),
                    "hashtags": "",
                    "externalUrl": links[0] if links else "",
                    "hasMedia": False,
                    "text": " ".join(str(row.get("description") or "").split()),
                    "createdAt": str(row.get("createdAt") or "").strip(),
                    "source": str(row.get("source") or "").strip(),
                }
            )
        elif not qualified_only and record_type:
            item_id = str(row.get("uri") or row.get("did") or "").strip()
            dedupe_key = f"bsky:{record_type}:{item_id}"
            if not item_id or dedupe_key in seen:
                continue
            seen.add(dedupe_key)
            normalized.append(
                {
                    "dedupeKey": dedupe_key,
                    "recordType": record_type,
                    "handle": str(row.get("authorHandle") or row.get("handle") or "").strip(),
                    "displayName": str(row.get("authorDisplayName") or row.get("displayName") or "").strip(),
                    "url": str(row.get("postUrl") or row.get("profileUrl") or "").strip(),
                    "likeCount": int(row.get("likeCount") or 0),
                    "repostCount": int(row.get("repostCount") or 0),
                    "replyCount": int(row.get("replyCount") or 0),
                    "quoteCount": int(row.get("quoteCount") or 0),
                    "followersCount": int(row.get("followersCount") or 0),
                    "verified": bool(row.get("verified")),
                    "contactEmails": ", ".join(emails),
                    "extractedLinks": ", ".join(links),
                    "hashtags": ", ".join(hashtags),
                    "externalUrl": str(row.get("externalUrl") or "").strip(),
                    "hasMedia": bool(row.get("hasMedia")),
                    "text": " ".join(str(row.get("text") or row.get("description") or "").split()),
                    "createdAt": str(row.get("createdAt") or "").strip(),
                    "source": str(row.get("source") or "").strip(),
                }
            )

    normalized.sort(
        key=lambda r: (
            1 if r["contactEmails"] else 0,
            int(r["likeCount"]),
            int(r["followersCount"]),
        ),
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
        "recordType",
        "handle",
        "displayName",
        "url",
        "likeCount",
        "repostCount",
        "replyCount",
        "quoteCount",
        "followersCount",
        "verified",
        "contactEmails",
        "extractedLinks",
        "hashtags",
        "externalUrl",
        "hasMedia",
        "text",
        "createdAt",
        "source",
    ]
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Monitor Bluesky handles & keywords for high-engagement posts and bio emails via Apify."
    )
    parser.add_argument(
        "--handles",
        nargs="*",
        default=[],
        help="Bluesky handles, DIDs, or profile URLs (defaults to sample handles if no search queries provided).",
    )
    parser.add_argument(
        "--search-queries",
        nargs="*",
        default=[],
        help="Optional Bluesky actor search queries.",
    )
    parser.add_argument(
        "--min-likes",
        type=int,
        default=10,
        help="Minimum likeCount for posts (default: 10).",
    )
    parser.add_argument(
        "--max-posts-per-actor",
        type=int,
        default=20,
        help="Max posts per actor feed (default: 20).",
    )
    parser.add_argument(
        "--max-items",
        type=int,
        default=100,
        help="Hard ceiling on dataset items returned (default: 100).",
    )
    parser.add_argument(
        "--no-posts",
        action="store_true",
        help="Collect profiles only without author feed posts (includePosts=false).",
    )
    parser.add_argument(
        "--include-reposts",
        action="store_true",
        help="Include reposts in author feeds (excludeReposts=false).",
    )
    parser.add_argument(
        "--all-rows",
        action="store_true",
        help="Export all returned rows without filtering for posts or profile bio emails.",
    )
    parser.add_argument("--timeout", type=int, default=120, help="Sync run timeout in seconds.")
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="Output format.")
    parser.add_argument(
        "--output",
        default="bluesky_monitor_results.csv",
        help="Output file path (default: bluesky_monitor_results.csv).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print exact Apify endpoint and JSON payload without spending credits.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    handles = list(args.handles)
    search_queries = list(args.search_queries)
    if not handles and not search_queries:
        handles = list(DEFAULT_HANDLES)

    endpoint = build_endpoint(args.timeout)
    payload = {
        "handles": handles,
        "searchQueries": search_queries,
        "includePosts": not args.no_posts,
        "excludeReposts": not args.include_reposts,
        "minLikes": args.min_likes,
        "maxPostsPerActor": args.max_posts_per_actor,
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
    rows = normalize_bluesky_rows(
        raw_rows,
        min_likes=args.min_likes,
        qualified_only=not args.all_rows,
    )

    output_path = Path(args.output)
    if args.format == "json" and args.output == "bluesky_monitor_results.csv":
        output_path = Path("bluesky_monitor_results.json")

    write_output(rows, output_path, args.format)
    print(f"Wrote {len(rows)} Bluesky items (from {len(raw_rows)} raw rows) to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
