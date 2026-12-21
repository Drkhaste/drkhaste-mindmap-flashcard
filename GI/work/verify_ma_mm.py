# -*- coding: utf-8 -*-
"""Verify the malabsorption mind map structure (MML v2)."""
import os
import re
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PATH = os.path.join(BASE, "mindmap-malabsorption-gi-disorders.md")
TOPICS_PATH = os.path.join(BASE, "work", "malabsorption-gi-disorders.topics.txt")

expected = []
with open(TOPICS_PATH, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^\d+\.\s+(.+)$", line.strip())
        if m:
            expected.append(m.group(1))

text = open(PATH, encoding="utf-8").read()
lines = text.splitlines()
problems = []

# topic markers
markers = [(i, ln) for i, ln in enumerate(lines, start=1) if ln.startswith("### مبحث:")]
print("topic markers:", len(markers))
if len(markers) != 10:
    problems.append(f"expected 10 topic markers, got {len(markers)}")
for n, (i, ln) in enumerate(markers[:10]):
    title = ln[len("### مبحث:"):].strip()
    if n < len(expected) and title != expected[n]:
        problems.append(f"marker {n+1} line {i}: {title!r} != {expected[n]!r}")
    print(f"  {i:4d}  {title}")

# maps
maps = []
for i, ln in enumerate(lines, start=1):
    if ln.startswith("--- نقشه:"):
        maps.append({"line": i, "title": ln, "heads": []})

print("maps:", len(maps))
if len(maps) < 10:
    problems.append(f"only {len(maps)} maps")

all_heads = [(i, ln) for i, ln in enumerate(lines, start=1) if re.match(r"^#{1,6}\s", ln)]

for idx, m in enumerate(maps):
    nxt = maps[idx + 1]["line"] if idx + 1 < len(maps) else 10**9
    block = [(i, ln) for (i, ln) in all_heads if m["line"] <= i < nxt]
    roots = [(i, ln) for (i, ln) in block if re.match(r"^#\s", ln)]
    if len(roots) != 1:
        problems.append(f"map line {m['line']}: {len(roots)} roots")
        continue
    # level jumps within map
    prev = len(roots[0][1]) - len(roots[0][1].lstrip("#"))
    for i, ln in block[1:]:
        lvl = len(ln) - len(ln.lstrip("#"))
        if lvl > prev + 1:
            problems.append(f"map line {m['line']}: level jump {prev} -> {lvl} at line {i}: {ln[:60]}")
        if lvl == 1:
            problems.append(f"map line {m['line']}: second root at line {i}")
        prev = lvl

    branches = [(i, ln) for (i, ln) in block if re.match(r"^##\s", ln)]
    if not (3 <= len(branches) <= 7):
        problems.append(f"map line {m['line']}: {len(branches)} branches (want 3-7)")
    print(f"map line {m['line']:4d}: {len(branches)} branches, {len(block)} headings")
    for idx, (pos, ln) in enumerate(branches):
        end = branches[idx + 1][0] if idx + 1 < len(branches) else 10**9
        kids = [(i, l) for (i, l) in block if pos < i < end and re.match(r"^###\s", l)]
        if not (2 <= len(kids) <= 5):
            problems.append(f"map line {m['line']}: branch {ln[:50]!r} has {len(kids)} kids (want 2-5)")
        # title length
        title = re.sub(r"^#{2,6}\s*", "", ln)
        title = re.sub(r"^\{[^}]*\}\s*", "", title)
        if len(title.split()) > 8:
            problems.append(f"map line {m['line']}: long branch title ({len(title.split())} words): {title}")

# forbidden content
print("html tags:", len(re.findall(r"<[a-zA-Z/][^>]{0,40}>", text)))
print("http links:", len(re.findall(r"https?://", text)))
print("images:", len(re.findall(r"!\[", text)))
print("markdown links:", len(re.findall(r"\[[^\]]*\]\(", text)))
print("colors:", len(re.findall(r"\{(red|purple|yellow|orange|green|blue|teal|pink|dark)\}", text)))
if len(re.findall(r"<[a-zA-Z/][^>]{0,40}>", text)):
    problems.append("html present")
if re.search(r"https?://", text):
    problems.append("url present")
if re.search(r"!\[", text):
    problems.append("image present")
if re.search(r"\[[^\]]*\]\(", text):
    problems.append("link present")

# no trailing commentary
tail = "\n".join(lines[-6:])
if tail.strip().startswith("### مبحث"):
    problems.append("content ends with a topic marker")

# max heading depth
print("max heading level:", max(len(l) - len(l.lstrip("#")) for l in lines if re.match(r"^#{1,6}\s", l)))
print("total headings:", len(re.findall(r"^#{1,6}\s", text, flags=re.M)))

if problems:
    print("\nPROBLEMS:", len(problems))
    for p in problems[:40]:
        print(" -", p)
    sys.exit(1)
print("\nMINDMAP STRUCTURE CHECKS PASSED")