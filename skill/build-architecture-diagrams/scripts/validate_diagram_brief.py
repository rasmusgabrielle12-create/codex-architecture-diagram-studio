#!/usr/bin/env python3
"""Validate a Markdown nine-field architecture diagram brief."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


FIELDS = (
    "Pattern",
    "Pipeline",
    "Direction",
    "Section sequence",
    "Color system",
    "Groups",
    "Node inventory",
    "States and marks",
    "Visual language",
)
PLACEHOLDER_RE = re.compile(r"\{\{|\}\}|<[^>]+>|\bTODO\b", re.IGNORECASE)


def parse_rows(text: str) -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2:
            rows[cells[0].casefold()] = " | ".join(cells[1:]).strip()
    return rows


def validate(text: str) -> tuple[list[str], list[str]]:
    rows = parse_rows(text)
    errors: list[str] = []
    warnings: list[str] = []
    for field in FIELDS:
        value = rows.get(field.casefold())
        if value is None:
            errors.append(f"Missing field: {field}")
        elif not value or value in {"—", "-"}:
            errors.append(f"Empty field: {field}")
        elif PLACEHOLDER_RE.search(value):
            errors.append(f"Unresolved placeholder in field: {field}")

    pipeline = rows.get("pipeline", "").casefold()
    audience_match = re.search(r"(?im)^\s*-?\s*Audience\s*:\s*(.+)$", text)
    audience = audience_match.group(1).casefold() if audience_match else ""
    if any(term in audience for term in ("client", "review", "executive", "客户", "评审", "汇报")):
        if any(term in pipeline for term in ("image generation", "生图", "png")):
            errors.append("External/review audience cannot use image generation as the final pipeline")

    if "TBD" in text:
        warnings.append("Brief contains unresolved TBD items")
    if not re.search(r"(?im)^##\s+Edges and relationships\s*$", text):
        warnings.append("No explicit edges and relationships section")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path, help="Markdown diagram brief")
    args = parser.parse_args()
    if not args.brief.is_file():
        print(f"ERROR: file not found: {args.brief}", file=sys.stderr)
        return 2
    errors, warnings = validate(args.brief.read_text(encoding="utf-8"))
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASS: all {len(FIELDS)} required fields found; {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
