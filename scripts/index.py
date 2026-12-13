#!/usr/bin/env python3
"""Rebuild README.md from solution files."""

from __future__ import annotations

from collections import defaultdict
from datetime import date

from common import ROOT, SOLUTIONS, parse_front_matter

TOPIC_ORDER = [
    "arrays",
    "strings",
    "hashing",
    "two-pointers",
    "sliding-window",
    "stack",
    "sorting",
    "binary-search",
    "bit-manipulation",
    "graphs",
    "math",
    "greedy",
    "design",
    "sql",
    "other",
]


def load_problems() -> list[dict[str, str]]:
    problems = []
    for path in SOLUTIONS.rglob("*.md"):
        meta = parse_front_matter(path.read_text())
        if "id" not in meta:
            continue
        rel = path.relative_to(ROOT).as_posix()
        meta["path"] = rel
        meta["topic"] = meta.get("topic") or path.parent.name
        problems.append(meta)
    problems.sort(key=lambda p: int(p["id"]))
    return problems


def render(problems: list[dict[str, str]]) -> str:
    by_topic: dict[str, list[dict[str, str]]] = defaultdict(list)
    for p in problems:
        by_topic[p["topic"]].append(p)

    topics = [t for t in TOPIC_ORDER if t in by_topic]
    topics += sorted(t for t in by_topic if t not in TOPIC_ORDER)

    lines = [
        "# LeetCode solutions",
        "",
        "Java solutions and short notes from practice. One file per problem, grouped by topic.",
        "",
        f"**{len(problems)} problems** as of {date.today().isoformat()}.",
        "",
        "## Add a new solution",
        "",
        "```bash",
        'python scripts/new.py --id 1 --title "Two Sum" --topic hashing --difficulty Easy',
        "python scripts/index.py   # refresh this README",
        "git add solutions README.md && git commit -m \"Add 1 Two Sum\" && git push",
        "```",
        "",
        "Paste your `class Solution` and notes into the generated file under `solutions/<topic>/`.",
        "",
        "## Notes",
        "",
        "- [Bit manipulation](notes/bit-manipulation.md)",
        "",
        "## Index",
        "",
    ]

    for topic in topics:
        items = by_topic[topic]
        lines.append(f"### {topic} ({len(items)})")
        lines.append("")
        lines.append("| # | Title | Difficulty |")
        lines.append("| --- | --- | --- |")
        for p in items:
            title = p.get("title", "")
            diff = p.get("difficulty", "")
            url = p.get("leetcode", "")
            path = p["path"]
            name = f"[{title}]({path})"
            if url:
                name += f" ([LC]({url}))"
            lines.append(f"| {p['id']} | {name} | {diff} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    text = render(load_problems())
    (ROOT / "README.md").write_text(text)
    print(f"wrote README.md ({text.count('| ') // 4} table rows approx)")


if __name__ == "__main__":
    main()
