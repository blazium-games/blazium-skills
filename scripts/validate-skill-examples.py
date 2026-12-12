#!/usr/bin/env python3
"""Validate Blazium skill examples against backend-contract.json or a live MCP catalog."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "scripts" / "backend-contract.json"
SKILLS_DIR = ROOT / "skills"

CLI_RE = re.compile(r"blazium-cli[ \t]+([a-z][a-z0-9-]*)")
COND_OPEN_RE = re.compile(r"<!--\s*blazium:if\s+([a-zA-Z0-9_,\s-]+)\s*-->")
COND_CLOSE_RE = re.compile(r"<!--\s*blazium:endif\s*-->")
JS_CALL_RE = re.compile(r"\bblazium\.([a-zA-Z_][a-zA-Z0-9_]*)\.([a-zA-Z_][a-zA-Z0-9_]*)\s*\(")
IGNORE_VERBS = frozenset({"verbs", "description", "spec", "and", "or", "the"})
VALID_CONDITIONS = frozenset({"mcp", "cli", "direct"})


def fetch_live_catalog(url: str) -> set[str]:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {},
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    tools = (data.get("result") or {}).get("tools") or []
    return {t["name"] for t in tools if isinstance(t, dict) and t.get("name")}


def camel_to_snake(name: str) -> str:
    return re.sub(r"([A-Z])", r"_\1", name).lower().lstrip("_")


def validate_skill_file(path: Path, cli_verbs: set[str], denylist: list[str], live_tools: set[str] | None) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)

    # 1. Verify conditional blazium:if / blazium:endif markers are balanced and valid.
    depth = 0
    for idx, line in enumerate(text.splitlines(), 1):
        m_open = COND_OPEN_RE.search(line)
        if m_open:
            depth += 1
            for tok in m_open.group(1).split(","):
                t = tok.strip().lower()
                if t not in VALID_CONDITIONS:
                    errors.append(f"{rel}:{idx} invalid blazium:if condition {t!r}")
        if COND_CLOSE_RE.search(line):
            depth -= 1
            if depth < 0:
                errors.append(f"{rel}:{idx} unmatched <!-- blazium:endif -->")
    if depth != 0:
        errors.append(f"{rel}: unclosed <!-- blazium:if --> block (depth={depth})")

    # 2. Validate CLI verbs against backend-contract.json.
    for m in CLI_RE.finditer(text):
        verb = m.group(1)
        if verb in IGNORE_VERBS:
            continue
        if verb not in cli_verbs:
            # Skip denylist warnings that explicitly say "Do not invent".
            line_start = text.rfind("\n", 0, m.start()) + 1
            line_end = text.find("\n", m.end())
            line = text[line_start:line_end if line_end != -1 else None]
            if re.search(r"do not invent|invented|denylist|not a verb|not\s+\*\*?\s*`blazium-cli|\*\*not\*\*\s+`blazium-cli", line, re.I):
                continue
            if any(bad in line for bad in denylist):
                continue
            errors.append(f"{rel}: unknown CLI verb `blazium-cli {verb}`")

    # 3. When a live JustAMCP catalog is provided, validate JS Code-Mode tool examples against it.
    if live_tools is not None:
        for m in JS_CALL_RE.finditer(text):
            ns, method = m.group(1), m.group(2)
            if ns in {"images"}:
                continue
            cand = f"{ns}_{camel_to_snake(method)}"
            if cand not in live_tools and f"blazium_{cand}" not in live_tools:
                errors.append(f"{rel}: JS example blazium.{ns}.{method}() not found in live catalog")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Blazium skill examples.")
    parser.add_argument("--catalog-url", default="", help="Optional live JustAMCP URL for live tool check")
    args = parser.parse_args()

    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    cli_verbs = set((contract.get("cli") or {}).get("verbs") or [])
    denylist = list((contract.get("cli") or {}).get("denylist") or [])

    live_tools: set[str] | None = None
    if args.catalog_url:
        try:
            live_tools = fetch_live_catalog(args.catalog_url)
            print(f"loaded {len(live_tools)} live tools from {args.catalog_url}")
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            print(f"error: failed to fetch live catalog from {args.catalog_url}: {exc}", file=sys.stderr)
            return 1

    all_errors: list[str] = []
    checked = 0
    for md in sorted(SKILLS_DIR.glob("*/SKILL.md")) + sorted(SKILLS_DIR.glob("*/references/*.md")):
        checked += 1
        all_errors.extend(validate_skill_file(md, cli_verbs, denylist, live_tools))

    if all_errors:
        for err in all_errors:
            print(err, file=sys.stderr)
        print(f"{len(all_errors)} skill example validation error(s)", file=sys.stderr)
        return 1
    print(f"validated {checked} skill/reference markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
