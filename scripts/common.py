from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "solutions"

FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def slugify(title: str) -> str:
    s = title.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def leetcode_url(title: str) -> str:
    return f"https://leetcode.com/problems/{slugify(title)}/"


def filename(problem_id: int, title: str) -> str:
    return f"{problem_id:04d}-{slugify(title)}.md"


def parse_front_matter(text: str) -> dict[str, str]:
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return {}
    data: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def indent_java(lines: list[str]) -> str:
    indent = 0
    out: list[str] = []
    for raw in lines:
        s = raw.strip()
        if not s:
            out.append("")
            continue
        leading_close = 1 if s.startswith("}") or s.startswith("]") else 0
        indent = max(0, indent - leading_close)
        out.append(("    " * indent) + s)
        indent += s.count("{") - (s.count("}") - leading_close)
        indent = max(0, indent)
    return "\n".join(out).rstrip() + "\n"
