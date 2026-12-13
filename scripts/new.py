#!/usr/bin/env python3
"""Create a stub Markdown file for a new LeetCode solution."""

from __future__ import annotations

import argparse
import sys
from string import Template

from common import ROOT, SOLUTIONS, filename, leetcode_url
from topics import DEFAULT_TOPIC, TOPICS

TEMPLATE = Template((ROOT / "templates" / "solution.md").read_text())


def main() -> int:
    p = argparse.ArgumentParser(description="Add a new LeetCode solution stub")
    p.add_argument("--id", type=int, required=True, help="LeetCode problem number")
    p.add_argument("--title", required=True, help='Problem title, e.g. "Two Sum"')
    p.add_argument("--topic", help="Folder under solutions/, e.g. hashing")
    p.add_argument("--difficulty", default="Easy", help="Easy / Medium / Hard")
    p.add_argument("--language", default="Java")
    p.add_argument("--solved", default="")
    p.add_argument("--runtime", default="—")
    p.add_argument("--memory", default="—")
    args = p.parse_args()

    topic = args.topic or TOPICS.get(args.id, DEFAULT_TOPIC)
    dest_dir = SOLUTIONS / topic
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / filename(args.id, args.title)
    if dest.exists():
        print(f"already exists: {dest.relative_to(ROOT)}", file=sys.stderr)
        return 1

    text = TEMPLATE.substitute(
        id=args.id,
        title=args.title,
        difficulty=args.difficulty,
        topic=topic,
        language=args.language,
        url=leetcode_url(args.title),
        solved=args.solved or "YYYY-MM-DD",
        runtime=args.runtime,
        memory=args.memory,
    )
    dest.write_text(text)
    print(dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
