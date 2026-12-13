#!/usr/bin/env python3
"""One-time import of LeetCode_Practice_Notes.docx into solutions/."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from common import ROOT, SOLUTIONS, filename, indent_java, leetcode_url
from topics import DEFAULT_TOPIC, TOPICS

DOCX = Path("/Users/manishvattamwar/Downloads/leetcode/LeetCode_Practice_Notes.docx")
W_P = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"
W_T = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"

BODY_HEADER = re.compile(r"^(\d+)\.\s+(\d+)\.\s+(.+)$")
SOLUTION_HEADER = re.compile(r"^My Solution(?:\s+(\d+))?\s+\((\w+)\)(.*)$")
SKIP_OFFICIAL = {"Problem", "Examples", "Constraints", "Follow-up"}


def paragraphs(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    root = ET.fromstring(xml)
    paras: list[str] = []
    for p in root.iter(W_P):
        text = "".join(t.text or "" for t in p.iter(W_T)).strip()
        if text:
            paras.append(text)
    return paras


def is_body_header(line: str) -> bool:
    return bool(BODY_HEADER.match(line)) and "—" not in line and "–" not in line


def split_problems(paras: list[str]) -> list[list[str]]:
    starts: list[int] = []
    for i, line in enumerate(paras):
        if is_body_header(line):
            starts.append(i)
    blocks = []
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(paras)
        blocks.append(paras[start:end])
    return blocks


def parse_meta_line(line: str) -> dict[str, str]:
    data = {"difficulty": "", "solved": "", "runtime": "—", "memory": "—"}
    diff = re.search(r"\b(Easy|Medium|Hard|TBD)\b", line, re.I)
    if diff:
        word = diff.group(1)
        data["difficulty"] = word[:1].upper() + word[1:].lower() if word.upper() != "TBD" else "TBD"
        if word.upper() == "TBD":
            data["difficulty"] = "TBD"
        elif word.lower() == "easy":
            data["difficulty"] = "Easy"
        elif word.lower() == "medium":
            data["difficulty"] = "Medium"
        elif word.lower() == "hard":
            data["difficulty"] = "Hard"
    solved = re.search(r"Solved:\s*(.+?)(?:\s*[•·]|$)", line, re.I)
    if solved:
        data["solved"] = solved.group(1).strip()
    runtime = re.search(r"Runtime:\s*(.+?)(?:\s*[•·]|$)", line, re.I)
    if runtime:
        data["runtime"] = runtime.group(1).strip()
    memory = re.search(r"Memory:\s*(.+?)\s*$", line, re.I)
    if memory:
        data["memory"] = memory.group(1).strip()
    return data


def extract_sections(block: list[str]) -> dict:
    header = BODY_HEADER.match(block[0])
    assert header, block[0]
    seq, pid, title = header.group(1), int(header.group(2)), header.group(3).strip()
    meta = parse_meta_line(block[1]) if len(block) > 1 else {}
    if not meta.get("difficulty"):
        meta["difficulty"] = "Unknown"

    solutions: list[dict[str, str]] = []
    notes: list[str] = []
    mode = "skip"
    current: dict[str, str] | None = None
    code_lines: list[str] = []

    def flush():
        nonlocal current, code_lines
        if current is not None:
            lang = current["language"]
            body = code_lines[:]
            current["code"] = indent_java(body) if lang.lower() == "java" else "\n".join(body).rstrip() + "\n"
            solutions.append(current)
        current = None
        code_lines = []

    for line in block[2:]:
        if line in SKIP_OFFICIAL:
            flush()
            mode = "skip"
            continue
        if SOLUTION_HEADER.match(line):
            flush()
            m = SOLUTION_HEADER.match(line)
            extra = (m.group(3) or "").strip(" —-")
            label = f"Solution {m.group(1)}" if m.group(1) else "Solution"
            if extra:
                label = f"{label} — {extra}"
            current = {"label": label, "language": m.group(2)}
            mode = "code"
            continue
        if line == "MY NOTES":
            flush()
            mode = "notes"
            continue
        if mode == "skip":
            continue
        if mode == "code":
            code_lines.append(line)
        elif mode == "notes":
            notes.append(line)

    flush()
    return {
        "seq": seq,
        "id": pid,
        "title": title,
        "meta": meta,
        "solutions": solutions,
        "notes": notes,
    }


def yaml_escape(value: str) -> str:
    return value.replace('"', '\\"')


def render(problem: dict) -> str:
    pid = problem["id"]
    title = problem["title"]
    meta = problem["meta"]
    topic = TOPICS.get(pid, DEFAULT_TOPIC)
    language = problem["solutions"][0]["language"] if problem["solutions"] else "Java"
    url = leetcode_url(title)
    notes = "\n\n".join(problem["notes"]).strip()
    if not notes:
        notes = "_No notes yet._"

    lines = [
        "---",
        f"id: {pid}",
        f'title: "{yaml_escape(title)}"',
        f"difficulty: {meta.get('difficulty', '')}",
        f"topic: {topic}",
        f"language: {language}",
        f"leetcode: {url}",
        f"solved: {meta.get('solved', '')}",
        "---",
        "",
        f"# {pid}. {title}",
        "",
        f"{meta.get('difficulty', '')} · {language} · [LeetCode]({url})",
        "",
        f"**Solved:** {meta.get('solved') or '—'} · **Runtime:** {meta.get('runtime') or '—'} · **Memory:** {meta.get('memory') or '—'}",
        "",
        "## Approach",
        "",
        notes,
        "",
    ]

    sols = problem["solutions"]
    if not sols:
        lines += ["## Solution", "", "_No code imported._", ""]
    elif len(sols) == 1:
        s = sols[0]
        fence = s["language"].lower()
        heading = "Solution" if s["label"] == "Solution" else s["label"]
        lines += [f"## {heading}", "", f"```{fence}", s["code"].rstrip(), "```", ""]
    else:
        for s in sols:
            fence = s["language"].lower()
            lines += [f"## {s['label']}", "", f"```{fence}", s["code"].rstrip(), "```", ""]

    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    paras = paragraphs(DOCX)
    blocks = split_problems(paras)
    print(f"found {len(blocks)} problems")
    for block in blocks:
        problem = extract_sections(block)
        topic = TOPICS.get(problem["id"], DEFAULT_TOPIC)
        dest_dir = SOLUTIONS / topic
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / filename(problem["id"], problem["title"])
        dest.write_text(render(problem))
        print(dest.relative_to(ROOT))


if __name__ == "__main__":
    main()
