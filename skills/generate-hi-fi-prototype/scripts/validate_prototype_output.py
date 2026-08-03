#!/usr/bin/env python3
"""Validate traceability among prototype routes, page requirements, and showcase entries."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REQUIRED_HEADINGS = (
    "## 页面目标",
    "## 使用角色与时机",
    "## 入口与去向",
    "## 核心信息与布局",
    "## 关键操作与闭环",
    "## 状态、权限与异常",
    "## Mock 数据",
    "## 验收点",
)
REQUIRED_PAGE_FIELDS = ("id", "title", "client", "route", "component", "requirements", "showcaseRoute")


def frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_prototype_output.py <prototype-output-directory>")
        return 2
    root = Path(sys.argv[1]).resolve()
    manifest_path = root / "docs" / "page-manifest.json"
    if not manifest_path.is_file():
        print("ERROR: docs/page-manifest.json is missing")
        return 1
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid manifest JSON: {exc}")
        return 1
    pages = manifest.get("pages")
    if not isinstance(pages, list) or not pages:
        print("ERROR: manifest must contain a non-empty pages array")
        return 1

    errors: list[str] = []
    ids: set[str] = set()
    routes: set[str] = set()
    showcase_routes: set[str] = set()
    for number, page in enumerate(pages, start=1):
        if not isinstance(page, dict):
            errors.append(f"page {number}: entry must be an object")
            continue
        missing = [field for field in REQUIRED_PAGE_FIELDS if not isinstance(page.get(field), str) or not page[field].strip()]
        if missing:
            errors.append(f"page {number}: missing {', '.join(missing)}")
            continue
        page_id = page["id"]
        if page_id in ids:
            errors.append(f"duplicate page id: {page_id}")
        ids.add(page_id)
        if page["route"] in routes:
            errors.append(f"duplicate page route: {page['route']}")
        routes.add(page["route"])
        if page["showcaseRoute"] in showcase_routes:
            errors.append(f"duplicate showcase route: {page['showcaseRoute']}")
        showcase_routes.add(page["showcaseRoute"])

        component = root / page["component"]
        if not component.is_file():
            errors.append(f"{page_id}: component not found: {page['component']}")
        requirements = root / page["requirements"]
        if not requirements.is_file():
            errors.append(f"{page_id}: requirement file not found: {page['requirements']}")
            continue
        text = requirements.read_text(encoding="utf-8")
        metadata = frontmatter(text)
        for field in ("id", "client", "route"):
            if metadata.get(field) != page[field]:
                errors.append(f"{page_id}: requirement frontmatter {field} does not match manifest")
        for heading in REQUIRED_HEADINGS:
            if heading not in text:
                errors.append(f"{page_id}: requirement file lacks '{heading}'")

    if errors:
        print("Prototype traceability validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Prototype traceability validation passed for {len(pages)} pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
