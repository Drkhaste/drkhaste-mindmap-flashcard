# -*- coding: utf-8 -*-
"""Extra quality checks on the IBS mind map: branch/child balance, colors, sizes."""
import os
import re
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PATH = os.path.join(BASE, "mindmap-irritable-bowel-syndrome.md")

text = open(PATH, encoding="utf-8").read()
lines = text.splitlines()

problems = []
maps = []
current = None
for i, ln in enumerate(lines, start=1):
    if ln.startswith("### مبحث:"):
        current = ln
        maps.append({"topic": current, "start": i, "maps": []})
    elif ln.startswith("--- نقشه:"):
        maps[-1]["maps"].append(i)

print("topics:", len(maps))
print("maps:", sum(len(m["maps"]) for m in maps))

# heading analysis per map
for m in maps:
    seg_start = m["maps"][0]
    seg_end = m["maps"][1] - 1 if len(m["maps"]) > 1 else len(lines)
    block = lines[seg_start:seg_end]
    heads = [(j, ln) for j, ln in enumerate(block) if re.match(r"^#{1,6}\s", ln)]
    if len(heads) < 2:
        problems.append(f"line {m['start']}: map with <2 headings")
        continue
    roots = [h for h in heads if h[1].startswith("# ")]
    if len(roots) != 1:
        problems.append(f"line {m['start']}: {len(roots)} roots")

    branches = [h for h in heads if re.match(r"^## (?![#])", h[1])]
    if not (3 <= len(branches) <= 7):
        problems.append(f"line {m['start']}: {len(branches)} branches (want 3-7)")

    # children per branch
    for idx, (pos, ln) in enumerate(branches):
        end = branches[idx + 1][0] if idx + 1 < len(branches) else len(block)
        children = [h for h in heads if pos < h[0] < end and h[1].startswith("### ")]
        if not (2 <= len(children) <= 5):
            problems.append(f"line {m['start']}: branch {ln[:50]!r} has {len(children)} children (want 2-5)")

# colors
colors = re.findall(r"\{(red|purple|yellow|orange|green|blue|teal|pink|dark)\}", text)
print("colored nodes:", len(colors))
from collections import Counter
print("colors:", dict(Counter(colors)))
if len(colors) > 40:
    problems.append(f"too many colored nodes: {len(colors)}")

# long headings
for i, ln in enumerate(lines, start=1):
    m = re.match(r"^(#{1,6})\s+(.*)$", ln)
    if m and len(m.group(2)) > 70:
        problems.append(f"line {i}: long heading ({len(m.group(2))} chars): {m.group(2)[:60]!r}")

# tail check: no commentary after last map
tail = "\n".join(lines[-8:])
if tail.strip().startswith("### مبحث") or "TODO" in tail:
    problems.append("unexpected content at end")

print("headings:", len(re.findall(r"^#{1,6}\s", text, flags=re.M)))
print("lines:", len(lines))
if problems:
    print("PROBLEMS:", len(problems))
    for p in problems[:30]:
        print(" -", p)
    sys.exit(1)
print("ALL CHECKS PASSED")
