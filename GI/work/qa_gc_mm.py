# -*- coding: utf-8 -*-
import os, re

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "mindmap-gastrointestinal-cancers.md")
text = open(p, encoding="utf-8").read()
lines = text.splitlines()

topics = []
for line in open(os.path.join(BASE, "work", "gastrointestinal-cancers.topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith(("LESSON", "SOURCE", "COUNT")):
        continue
    if ". " in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

issues = []
print("first line:", repr(lines[0][:70]))
if not lines[0].startswith("### مبحث: "):
    issues.append("file does not start with topic marker")
if text.startswith("\n"):
    issues.append("leading blank line")

markers = [(i + 1, l[len("### مبحث: "):]) for i, l in enumerate(lines) if l.startswith("### مبحث: ")]
print("topic markers:", len(markers))
if [t for _, t in markers] != topics:
    issues.append("topic markers mismatch/order")

maps = [(i + 1, l) for i, l in enumerate(lines) if l.startswith("--- نقشه:")]
print("maps:", len(maps))
if any("| both" not in l for _, l in maps):
    issues.append("map without | both")

# split into segments per map
segs = []
start = None
for idx, (ln, l) in enumerate(maps):
    seg_start = idx + 1  # index in lines of line after map title
    segs.append((ln, l))

node_re = re.compile(r"^(#{1,6}) (.+)$")
dir_re = re.compile(r"^#{1,6} \{(\w+)(?::[^}]*)?\} ")
total_nodes = 0
for mi, (ln, l) in enumerate(maps):
    # find root: first heading after map line
    j = ln  # lines index (1-based) -> use j as 0-based next
    k = ln  # 1-based index of map line
    root = None
    while k < len(lines):
        k += 1
        if k > len(lines):
            break
        if lines[k - 1].strip() == "":
            continue
        m = node_re.match(lines[k - 1])
        if m:
            root = (k, m.group(1), m.group(2))
            break
    if root is None or root[1] != "#":
        issues.append("map %d has no # root near line %d" % (mi + 1, ln))
        continue
    # collect headings from root to next map/topic marker
    heads = []
    k = root[0]
    while k <= len(lines):
        raw = lines[k - 1]
        if raw.startswith("--- نقشه:"):
            break
        if raw.startswith("### مبحث: "):
            break
        m = node_re.match(raw)
        if m:
            heads.append((k, len(m.group(1)), m.group(2)))
        k += 1
    if not heads or heads[0][1] != 1:
        issues.append("map %d root not level 1" % (mi + 1))
        continue
    prev = 1
    for (lnn, lvl, title) in heads[1:]:
        if lvl > prev + 1:
            issues.append("map %d level jump %d -> %d at line %d (%s)" % (mi + 1, prev, lvl, lnn, title[:40]))
        if lvl > 6:
            issues.append("map %d too deep at line %d" % (mi + 1, lnn))
        prev = lvl
    total_nodes += len(heads)
    print("  map %2d line %3d: root=%s nodes=%d" % (mi + 1, ln, root[2][:40], len(heads)))

print("total headings/nodes:", total_nodes)

if "http" in text:
    issues.append("http/url present")
if "![" in text:
    issues.append("image syntax present")
if re.search(r"<[A-Za-z][^>]*>", text):
    issues.append("html-like tag present")
if re.search(r"^## \{|\{md\}", text, re.M):
    pass

print("\nissues:", len(issues))
for x in issues[:30]:
    print("  !", x)
