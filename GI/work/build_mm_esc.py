# -*- coding: utf-8 -*-
import os, re, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")
OUT = os.path.join(BASE, "mindmap-esophageal-diseases.md")

parts = ["mm_part1.md", "mm_part1b.md", "mm_part1c.md", "mm_part2.md", "mm_part2b.md",
         "mm_part2c.md", "mm_part3.md", "mm_part3b.md", "mm_part4.md", "mm_part4b.md", "mm_part4c.md"]

chunks = [open(os.path.join(WORK, p), encoding="utf-8").read().strip("\n") for p in parts]
text = "\n\n".join(chunks) + "\n"
open(OUT, "w", encoding="utf-8").write(text)
print("written", OUT, len(text), "chars")

problems = []
lines = text.splitlines()

topics_expected = []
for line in open(os.path.join(BASE, "work", "esophageal-diseases.topics.txt"), encoding="utf-8"):
    m = re.match(r"^\d+\.\s*(.+?)\s*$", line)
    if m:
        topics_expected.append(m.group(1))

markers = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("### مبحث:")]
print("topic markers:", len(markers))
if len(markers) != 11:
    problems.append("topic markers %d != 11" % len(markers))
for n, (i, l) in enumerate(markers):
    want = "### مبحث: " + topics_expected[n]
    if l != want:
        problems.append("marker %d line %d: %r != %r" % (n + 1, i, l, want))

map_lines = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")]
print("maps:", len(map_lines))
if len(map_lines) < 11:
    problems.append("too few maps")

map_idx = 0
for i, l in enumerate(lines, 1):
    if not l.startswith("--- نقشه:"):
        continue
    map_idx += 1
    end = len(lines)
    for j in range(i, len(lines)):
        if lines[j].startswith("--- نقشه:") or lines[j].startswith("### مبحث:"):
            end = j
            break
    block = lines[i:end]
    heads = [(j, h) for j, h in enumerate(block, i) if re.match(r"^#{1,6}\s", h)]
    roots = [h for j, h in heads if h.startswith("# ")]
    if len(roots) != 1:
        problems.append("map %d (line %d): %d roots" % (map_idx, i, len(roots)))
    for k in range(1, len(heads)):
        prev = len(heads[k - 1][1]) - 1
        cur = len(heads[k][1]) - 1
        if cur - prev > 1:
            problems.append("map %d: level jump %d->%d at line %d: %r" % (map_idx, prev, cur, heads[k][0], heads[k][1][:60]))
    branches = [(j, h) for j, h in heads if h.startswith("## ")]
    if not (3 <= len(branches) <= 7):
        problems.append("map %d line %d: %d branches (want 3-7)" % (map_idx, i, len(branches)))
    for b_i, (pos, br) in enumerate(branches):
        endb = branches[b_i + 1][0] if b_i + 1 < len(branches) else len(block)
        children = [h for j, h in heads if pos < j < endb and h.startswith("### ")]
        if not (2 <= len(children) <= 5):
            problems.append("map %d line %d: branch %r has %d children (want 2-5)" % (map_idx, i, br[:50], len(children)))
    for j, h in heads:
        title = re.sub(r"^#{1,6}\s*", "", h)
        if len(title) > 60:
            problems.append("map %d line %d: long heading (%d): %r" % (map_idx, j, len(title), title[:60]))
    for j, h in enumerate(block, i):
        if re.search(r"https?://|<[^>]{1,40}>|!\[", h):
            problems.append("map %d line %d: forbidden: %r" % (map_idx, j, h[:80]))

print("total headings:", len(re.findall(r"^#{1,6}\s", text, flags=re.M)))
print("colored directives:", len(re.findall(r"\{[a-z]+\}", text)))
print("map markers:", len(map_lines))

if problems:
    print("PROBLEMS:", len(problems))
    for p in problems[:50]:
        print(" -", p)
    sys.exit(1)
print("ALL CHECKS PASSED")
