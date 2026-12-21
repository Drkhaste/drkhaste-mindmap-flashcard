# -*- coding: utf-8 -*-
import os, re, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
OUT = os.path.join(BASE, "mindmap-esophageal-diseases.md")

text = open(OUT, encoding="utf-8").read()
lines = text.splitlines()
problems = []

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
        problems.append("marker %d line %d mismatch" % (n + 1, i))

map_lines = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")]
print("maps:", len(map_lines))
if len(map_lines) < 11:
    problems.append("too few maps")

def level(h):
    return len(h) - len(h.lstrip("#"))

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
    roots = [h for j, h in heads if level(h) == 1]
    if len(roots) != 1:
        problems.append("map %d line %d: %d roots" % (map_idx, i, len(roots)))
    for k in range(1, len(heads)):
        prev, cur = level(heads[k-1][1]), level(heads[k][1])
        if cur - prev > 1:
            problems.append("map %d: level jump %d->%d at line %d: %r" % (map_idx, prev, cur, heads[k][0], heads[k][1][:60]))
    branches = [(j, h) for j, h in heads if level(h) == 2]
    if not (3 <= len(branches) <= 7):
        problems.append("map %d line %d: %d branches (want 3-7)" % (map_idx, i, len(branches)))
    for b_i, (pos, br) in enumerate(branches):
        endb = (branches[b_i + 1][0] if b_i + 1 < len(branches) else i + len(block))
        children = [h for j, h in heads if pos < j < endb and level(h) == 3]
        if not (2 <= len(children) <= 5):
            problems.append("map %d line %d: branch %r has %d children (want 2-5)" % (map_idx, i, br[:60], len(children)))
    for j, h in heads:
        title = re.sub(r"^#{1,6}\s*", "", h)
        if len(title) > 60:
            problems.append("map %d line %d: long heading (%d): %r" % (map_idx, j, len(title), title[:60]))
    for j, h in enumerate(block, i):
        if re.search(r"https?://|<[^>]{1,40}>|!\[", h):
            problems.append("map %d line %d: forbidden: %r" % (map_idx, j, h[:80]))

print("total headings:", len(re.findall(r"^#{1,6}\s", text, flags=re.M)))
print("colored directives:", len(re.findall(r"\{[a-z]+\}", text)))

if problems:
    print("PROBLEMS:", len(problems))
    for p in problems[:60]:
        print(" -", p)
    sys.exit(1)
print("ALL CHECKS PASSED")
