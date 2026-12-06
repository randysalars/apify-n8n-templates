#!/usr/bin/env python3
"""Idempotently add, update, or remove `?fpr=<CODE>` on Randy's Apify Store Actor URLs.

Targets:
- README.md
- workflows/*.json
- starters/python/*.py
- docs/**/*.md
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from pathlib import Path


APIFY_ACTOR_URL_RE = re.compile(
    r"https://apify\.com/potent_armadillo_rf6/[a-z0-9-]+(?:\?[^\s)\"'\\<>\]}]*)?(?:#[^\s)\"'\\<>\]}]*)?"
)


def rewrite_actor_url(raw_url: str, code: str | None, *, remove: bool = False) -> str:
    trailing = ""
    while raw_url and raw_url[-1] in ".,;:":
        trailing = raw_url[-1] + trailing
        raw_url = raw_url[:-1]

    parts = urllib.parse.urlsplit(raw_url)
    params = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True) if k != "fpr"]
    if not remove and code:
        params.append(("fpr", code))

    new_query = urllib.parse.urlencode(params)
    updated = urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path, new_query, parts.fragment))
    return updated + trailing


def iter_target_files(root: Path) -> list[Path]:
    files: list[Path] = []
    readme = root / "README.md"
    if readme.is_file():
        files.append(readme)
    workflows_dir = root / "workflows"
    if workflows_dir.is_dir():
        files.extend(sorted(workflows_dir.glob("*.json")))
    starters_dir = root / "starters" / "python"
    if starters_dir.is_dir():
        files.extend(sorted(starters_dir.glob("*.py")))
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        files.extend(sorted(docs_dir.rglob("*.md")))
    return files


def transform_text(content: str, code: str | None, *, remove: bool = False) -> tuple[str, int]:
    changes = 0

    def _replace(match: re.Match[str]) -> str:
        nonlocal changes
        original = match.group(0)
        updated = rewrite_actor_url(original, code, remove=remove)
        if updated != original:
            changes += 1
        return updated

    new_content = APIFY_ACTOR_URL_RE.sub(_replace, content)
    return new_content, changes


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Safely apply or update ?fpr=<CODE> on Apify Actor URLs across the repo."
    )
    parser.add_argument(
        "positional_code",
        nargs="?",
        help="Apify affiliate code (alternative to --code).",
    )
    parser.add_argument(
        "--code",
        dest="flag_code",
        help="Apify affiliate partner code for ?fpr=<CODE>.",
    )
    parser.add_argument(
        "--remove",
        action="store_true",
        help="Remove ?fpr=... query parameters instead of adding/updating them.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview files and URL counts that would change without writing.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if any target file needs updating (useful in CI).",
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Repository root directory (defaults to parent of scripts/).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    code = (args.flag_code or args.positional_code or "").strip() or None

    if not args.remove and not code:
        print("Error: Provide an affiliate code via --code <CODE> (or pass --remove).", file=sys.stderr)
        return 2
    if args.remove and code:
        print("Error: Specify either --code <CODE> or --remove, not both.", file=sys.stderr)
        return 2
    if code and not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", code):
        print("Error: Affiliate code must match [A-Za-z0-9_-]{1,64}.", file=sys.stderr)
        return 2

    root = Path(args.root).resolve()
    target_files = iter_target_files(root)
    if not target_files:
        print(f"No target files found under {root}", file=sys.stderr)
        return 1

    total_changes = 0
    changed_files = 0
    for path in target_files:
        original = path.read_text(encoding="utf-8")
        updated, count = transform_text(original, code, remove=args.remove)
        if count > 0 and updated != original:
            changed_files += 1
            total_changes += count
            rel = path.relative_to(root)
            if args.dry_run or args.check:
                print(f"[would update] {rel} ({count} URL(s))")
            else:
                path.write_text(updated, encoding="utf-8")
                print(f"[updated] {rel} ({count} URL(s))")

    if args.check:
        if changed_files > 0:
            print(f"Check failed: {changed_files} file(s) ({total_changes} URL(s)) need updating.")
            return 1
        print("Check passed: all Apify Actor URLs are up to date.")
        return 0

    if changed_files == 0:
        print("No changes needed; all Apify Actor URLs already match.")
    elif args.dry_run:
        print(f"Dry run complete: {changed_files} file(s) ({total_changes} URL(s)) would be updated.")
    else:
        print(f"Updated {changed_files} file(s) ({total_changes} URL(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
