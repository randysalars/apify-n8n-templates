#!/usr/bin/env python3
"""Zero-dependency reliability and security auditor for n8n workflows and Python starters.

Inspects `workflows/*.json` and `starters/python/*.py` read-only using only the
Python 3 standard library.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from typing import Any


SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("apify_api_token", re.compile(r"apify_api_[A-Za-z0-9]{10,}")),
    ("slack_token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("slack_webhook", re.compile(r"hooks\.slack\.com/services/T[A-Z0-9]+/B[A-Z0-9]+/[A-Za-z0-9]+")),
    ("bearer_token", re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}")),
)

RELIABILITY_DOC_RE = re.compile(
    r"\b(retry|retries|error|timeout|rate[- ]?limit|idempoten|dedupe|filter|server-side|billing|cap)\b",
    re.IGNORECASE,
)

STDLIB_MODULES: frozenset[str] = getattr(sys, "stdlib_module_names", frozenset()) | {
    "__future__",
    "argparse",
    "ast",
    "csv",
    "json",
    "os",
    "pathlib",
    "re",
    "sys",
    "typing",
    "urllib",
}


def _find_secret_matches(text: str) -> list[str]:
    matches: list[str] = []
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            matches.append(label)
    return matches


def _audit_workflow(path: Path, repo_root: Path) -> tuple[dict[str, Any], list[dict[str, str]], list[dict[str, str]]]:
    rel_path = str(path.relative_to(repo_root))
    issues: list[dict[str, str]] = []
    advisories: list[dict[str, str]] = []

    raw_text = path.read_text(encoding="utf-8")
    secret_hits = _find_secret_matches(raw_text)
    for label in secret_hits:
        issues.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "hardcoded_secret",
                "message": f"Matched secret pattern ({label}) in {rel_path}",
            }
        )

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        issues.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "invalid_json",
                "message": f"Invalid JSON in {rel_path}: {exc.msg} (line {exc.lineno})",
            }
        )
        return (
            {
                "file": rel_path,
                "valid_json": False,
                "node_count": 0,
                "connection_source_count": 0,
                "retry_on_fail_nodes": [],
                "error_handling_nodes": [],
                "has_error_branch": False,
                "sticky_note_count": 0,
                "has_reliability_docs": False,
                "retry_or_error_configured": False,
                "secret_findings": secret_hits,
            },
            issues,
            advisories,
        )

    if not isinstance(data, dict):
        issues.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "invalid_structure",
                "message": f"Top-level JSON must be an object in {rel_path}",
            }
        )
        data = {}

    nodes = data.get("nodes")
    connections = data.get("connections")

    if not isinstance(nodes, list) or len(nodes) == 0:
        issues.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "empty_nodes",
                "message": f"Workflow {rel_path} must have a non-empty 'nodes' list",
            }
        )
        nodes_list: list[Any] = []
    else:
        nodes_list = nodes

    if not isinstance(connections, dict) or len(connections) == 0:
        issues.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "empty_connections",
                "message": f"Workflow {rel_path} must have a non-empty 'connections' object",
            }
        )
        connections_dict: dict[str, Any] = {}
    else:
        connections_dict = connections

    node_names: set[str] = set()
    retry_on_fail_nodes: list[str] = []
    error_handling_nodes: list[str] = []
    http_nodes: list[str] = []
    sticky_note_count = 0
    has_reliability_docs = False

    for idx, node in enumerate(nodes_list):
        if not isinstance(node, dict):
            issues.append(
                {
                    "scope": "workflow",
                    "file": rel_path,
                    "code": "invalid_node",
                    "message": f"Node index {idx} in {rel_path} is not an object",
                }
            )
            continue

        name = node.get("name")
        if not isinstance(name, str) or not name.strip():
            issues.append(
                {
                    "scope": "workflow",
                    "file": rel_path,
                    "code": "missing_node_name",
                    "message": f"Node index {idx} in {rel_path} is missing a valid 'name'",
                }
            )
            continue

        if name in node_names:
            issues.append(
                {
                    "scope": "workflow",
                    "file": rel_path,
                    "code": "duplicate_node_name",
                    "message": f"Duplicate node name '{name}' in {rel_path}",
                }
            )
        node_names.add(name)

        node_type = node.get("type", "")
        if node_type == "n8n-nodes-base.httpRequest":
            http_nodes.append(name)

        if bool(node.get("retryOnFail")):
            retry_on_fail_nodes.append(name)

        if node.get("onError") or bool(node.get("continueOnFail")):
            error_handling_nodes.append(name)

        if node_type == "n8n-nodes-base.stickyNote":
            sticky_note_count += 1
            params = node.get("parameters")
            if isinstance(params, dict):
                content = str(params.get("content", ""))
                if RELIABILITY_DOC_RE.search(content):
                    has_reliability_docs = True

    has_error_branch = False
    settings = data.get("settings")
    if isinstance(settings, dict) and settings.get("errorWorkflow"):
        has_error_branch = True

    for src_name, branches in connections_dict.items():
        if src_name not in node_names:
            issues.append(
                {
                    "scope": "workflow",
                    "file": rel_path,
                    "code": "missing_connection_source",
                    "message": f"Connection source '{src_name}' does not exist in nodes of {rel_path}",
                }
            )
        if not isinstance(branches, dict):
            continue
        for branch_name, branch_groups in branches.items():
            if branch_name == "error":
                has_error_branch = True
            if not isinstance(branch_groups, list):
                continue
            for group in branch_groups:
                if not isinstance(group, list):
                    continue
                for conn in group:
                    target = conn.get("node") if isinstance(conn, dict) else None
                    if not isinstance(target, str) or target not in node_names:
                        issues.append(
                            {
                                "scope": "workflow",
                                "file": rel_path,
                                "code": "missing_connection_target",
                                "message": f"Connection target '{target}' from '{src_name}' does not exist in nodes of {rel_path}",
                            }
                        )

    retry_or_error_configured = bool(
        retry_on_fail_nodes or error_handling_nodes or has_error_branch or sticky_note_count > 0
    )

    if http_nodes and not retry_on_fail_nodes and not error_handling_nodes and not has_error_branch:
        advisories.append(
            {
                "scope": "workflow",
                "file": rel_path,
                "code": "missing_http_retry_on_fail",
                "message": (
                    f"{rel_path} has {len(http_nodes)} HTTP Request node(s) without retryOnFail or an error branch; "
                    "enable retryOnFail in n8n for transient 429/5xx resilience."
                ),
            }
        )

    record = {
        "file": rel_path,
        "valid_json": True,
        "node_count": len(nodes_list),
        "connection_source_count": len(connections_dict),
        "http_node_count": len(http_nodes),
        "retry_on_fail_nodes": retry_on_fail_nodes,
        "error_handling_nodes": error_handling_nodes,
        "has_error_branch": has_error_branch,
        "sticky_note_count": sticky_note_count,
        "has_reliability_docs": has_reliability_docs,
        "retry_or_error_configured": retry_or_error_configured,
        "secret_findings": secret_hits,
    }
    return record, issues, advisories


def _collect_imported_modules(tree: ast.AST) -> tuple[list[str], list[str]]:
    modules: list[str] = []
    non_stdlib: list[str] = []
    seen_all: set[str] = set()
    seen_non_stdlib: set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top_mod = alias.name.split(".")[0]
                if top_mod not in seen_all:
                    seen_all.add(top_mod)
                    modules.append(top_mod)
                if top_mod not in STDLIB_MODULES and top_mod not in seen_non_stdlib:
                    seen_non_stdlib.add(top_mod)
                    non_stdlib.append(top_mod)
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                rel_name = f"{'.' * node.level}{node.module or ''}"
                if rel_name not in seen_all:
                    seen_all.add(rel_name)
                    modules.append(rel_name)
                if rel_name not in seen_non_stdlib:
                    seen_non_stdlib.add(rel_name)
                    non_stdlib.append(rel_name)
            elif node.module:
                top_mod = node.module.split(".")[0]
                if top_mod not in seen_all:
                    seen_all.add(top_mod)
                    modules.append(top_mod)
                if top_mod not in STDLIB_MODULES and top_mod not in seen_non_stdlib:
                    seen_non_stdlib.add(top_mod)
                    non_stdlib.append(top_mod)

    return modules, non_stdlib


def _audit_starter(path: Path, repo_root: Path) -> tuple[dict[str, Any], list[dict[str, str]]]:
    rel_path = str(path.relative_to(repo_root))
    issues: list[dict[str, str]] = []

    raw_text = path.read_text(encoding="utf-8")
    secret_hits = _find_secret_matches(raw_text)
    for label in secret_hits:
        issues.append(
            {
                "scope": "starter",
                "file": rel_path,
                "code": "hardcoded_secret",
                "message": f"Matched secret pattern ({label}) in {rel_path}",
            }
        )

    try:
        tree = ast.parse(raw_text, filename=str(path))
    except SyntaxError as exc:
        issues.append(
            {
                "scope": "starter",
                "file": rel_path,
                "code": "syntax_error",
                "message": f"Syntax error in {rel_path}: {exc.msg} (line {exc.lineno})",
            }
        )
        return (
            {
                "file": rel_path,
                "compiles": False,
                "supports_dry_run": False,
                "stdlib_only": False,
                "imports": [],
                "non_stdlib_imports": [],
                "secret_findings": secret_hits,
            },
            issues,
        )

    supports_dry_run = any(
        isinstance(node, ast.Constant) and node.value == "--dry-run"
        for node in ast.walk(tree)
    )
    if not supports_dry_run:
        issues.append(
            {
                "scope": "starter",
                "file": rel_path,
                "code": "missing_dry_run",
                "message": f"Starter {rel_path} does not define '--dry-run' support",
            }
        )

    imports, non_stdlib = _collect_imported_modules(tree)
    stdlib_only = len(non_stdlib) == 0
    if not stdlib_only:
        issues.append(
            {
                "scope": "starter",
                "file": rel_path,
                "code": "non_stdlib_import",
                "message": f"Starter {rel_path} imports non-stdlib module(s): {', '.join(non_stdlib)}",
            }
        )

    record = {
        "file": rel_path,
        "compiles": True,
        "supports_dry_run": supports_dry_run,
        "stdlib_only": stdlib_only,
        "imports": imports,
        "non_stdlib_imports": non_stdlib,
        "secret_findings": secret_hits,
    }
    return record, issues


def audit_repo(repo_root: Path) -> dict[str, Any]:
    """Audit all workflows and Python starters under ``repo_root`` without modifying files."""
    root = Path(repo_root).resolve()
    workflows_dir = root / "workflows"
    starters_dir = root / "starters" / "python"

    workflow_records: list[dict[str, Any]] = []
    starter_records: list[dict[str, Any]] = []
    critical_issues: list[dict[str, str]] = []
    advisories: list[dict[str, str]] = []

    if workflows_dir.is_dir():
        for wf_path in sorted(workflows_dir.glob("*.json")):
            record, wf_issues, wf_advisories = _audit_workflow(wf_path, root)
            workflow_records.append(record)
            critical_issues.extend(wf_issues)
            advisories.extend(wf_advisories)

    if starters_dir.is_dir():
        for py_path in sorted(starters_dir.glob("*.py")):
            record, py_issues = _audit_starter(py_path, root)
            starter_records.append(record)
            critical_issues.extend(py_issues)

    summary = {
        "workflow_count": len(workflow_records),
        "starter_count": len(starter_records),
        "critical_issue_count": len(critical_issues),
        "advisory_count": len(advisories),
        "workflows_with_retry_on_fail": sum(1 for w in workflow_records if w["retry_on_fail_nodes"]),
        "workflows_with_error_branch": sum(1 for w in workflow_records if w["has_error_branch"]),
        "workflows_with_sticky_docs": sum(1 for w in workflow_records if w["sticky_note_count"] > 0),
        "starters_supporting_dry_run": sum(1 for s in starter_records if s["supports_dry_run"]),
        "starters_stdlib_only": sum(1 for s in starter_records if s["stdlib_only"]),
        "status": "pass" if not critical_issues else "fail",
    }

    return {
        "repo_root": str(root),
        "summary": summary,
        "critical_issues": critical_issues,
        "advisories": advisories,
        "workflows": workflow_records,
        "starters": starter_records,
    }


def format_markdown(report: dict[str, Any]) -> str:
    """Render an audit report dictionary as Markdown."""
    summary = report["summary"]
    lines: list[str] = [
        "# Workflow & Starter Reliability Audit",
        "",
        f"- **Status:** `{summary['status']}`",
        f"- **Workflows audited:** {summary['workflow_count']}",
        f"- **Python starters audited:** {summary['starter_count']}",
        f"- **Critical issues:** {summary['critical_issue_count']}",
        f"- **Advisories:** {summary['advisory_count']}",
        f"- **Workflows with sticky-note setup/docs:** {summary['workflows_with_sticky_docs']}/{summary['workflow_count']}",
        f"- **Workflows with `retryOnFail` nodes:** {summary['workflows_with_retry_on_fail']}/{summary['workflow_count']}",
        f"- **Starters with `--dry-run`:** {summary['starters_supporting_dry_run']}/{summary['starter_count']}",
        f"- **Starters stdlib-only:** {summary['starters_stdlib_only']}/{summary['starter_count']}",
        "",
        "## Workflows",
        "",
        "| Workflow | Valid JSON | Nodes | Connections | Retry Nodes | Error Branch | Sticky Notes | Secrets |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    for wf in report["workflows"]:
        lines.append(
            f"| `{wf['file']}` | {'yes' if wf['valid_json'] else 'no'} | {wf['node_count']} | "
            f"{wf['connection_source_count']} | {len(wf['retry_on_fail_nodes'])} | "
            f"{'yes' if wf['has_error_branch'] else 'no'} | {wf['sticky_note_count']} | "
            f"{len(wf['secret_findings'])} |"
        )

    lines.extend(
        [
            "",
            "## Python Starters",
            "",
            "| Starter | Compiles | `--dry-run` | Stdlib Only | Secrets |",
            "| --- | --- | --- | --- | --- |",
        ]
    )

    for st in report["starters"]:
        lines.append(
            f"| `{st['file']}` | {'yes' if st['compiles'] else 'no'} | "
            f"{'yes' if st['supports_dry_run'] else 'no'} | "
            f"{'yes' if st['stdlib_only'] else 'no'} | {len(st['secret_findings'])} |"
        )

    if report["critical_issues"]:
        lines.extend(["", "## Critical Issues", ""])
        for item in report["critical_issues"]:
            lines.append(f"- **[{item['code']}]** `{item['file']}`: {item['message']}")

    if report["advisories"]:
        lines.extend(["", "## Advisories", ""])
        for item in report["advisories"]:
            lines.append(f"- **[{item['code']}]** `{item['file']}`: {item['message']}")

    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit n8n workflows and Python starters for structural reliability and secret hygiene."
    )
    parser.add_argument(
        "--repo-root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Repository root to inspect (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="markdown",
        help="Output format (default: markdown).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with status 1 if any critical issue is detected.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    report = audit_repo(Path(args.repo_root))
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report), end="")

    if args.strict and report["critical_issues"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
