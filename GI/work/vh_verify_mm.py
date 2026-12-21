# -*- coding: utf-8 -*-
import re, collections

PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-acute-viral-hepatitis.md"
text = open(PATH, encoding="utf-8").read()
lines = text.splitlines()

TOPICS = [
    "کلیات، ساختار و پاتوژنز هپاتیت‌های ویروسی",
    "تظاهرات بالینی و ارزیابی اولیه هپاتیت حاد",
    "هپاتیت A یا HAV",
    "هپاتیت B یا HBV",
    "هپاتیت D یا HDV",
    "هپاتیت C یا HCV",
    "هپاتیت E یا HEV",
    "نارسایی حاد کبد یا Acute Liver Failure",
    "مدیریت کلی هپاتیت حاد ویروسی",
    "پیشگیری و مقایسه نهایی هپاتیت‌های ویروسی",
]

topic_lines = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("### مبحث:")]
print("topic markers:", len(topic_lines))
ok_topics = True
for n, (i, l) in enumerate(topic_lines):
    expected = "### مبحث: " + TOPICS[n]
    if l != expected:
        ok_topics = False
        print("MISMATCH line", i, repr(l), "expected", repr(expected))
print("topics exact/order:", ok_topics and len(topic_lines) == 10)

map_lines = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")]
print("maps:", len(map_lines))

# split into map blocks
blocks = []
cur = None
for i, l in enumerate(lines, 1):
    if l.startswith("--- نقشه:"):
        if cur:
            blocks.append(cur)
        cur = {"start": i, "title": l, "lines": []}
    elif l.startswith("### مبحث:"):
        if cur:
            blocks.append(cur)
            cur = None
    elif cur is not None:
        cur["lines"].append(l)
if cur:
    blocks.append(cur)

print("blocks:", len(blocks))
total_nodes = 0
for bi, b in enumerate(blocks, 1):
    hdr = [l for l in b["lines"] if l.startswith("# ") and not l.startswith("## ")]
    if not hdr:
        print("map", bi, "NO ROOT"); continue
    if len(hdr) != 1 or not hdr[0].startswith("# "):
        print("map", bi, "root problem:", hdr[:3])
    root = hdr[0] if hdr else ""
    # headings inside
    heads = [(i, l) for i, l in enumerate(b["lines"], 1) if re.match(r"^(#{1,6})\s+(.*)$", l)]
    levels = [len(re.match(r"^(#{1,6})\s", l).group(1)) for i, l in heads]
    jumps = []
    for a, c in zip(levels, levels[1:]):
        if c > a + 1:
            jumps.append((a, c))
    maxdepth = max(levels) if levels else 0
    branches = [l for i, l in heads if l.startswith("## ")]
    children = collections.Counter()
    last_branch = None
    for i, l in heads:
        if l.startswith("## "):
            last_branch = l
        elif l.startswith("### "):
            children[last_branch] += 1
    print(f"map {bi}: root={root[:40]!r} nodes={len(heads)} branches={len(branches)} maxdepth={maxdepth} jumps={jumps}")
    print("   child counts:", [children.get(b, 0) for b in branches])
    total_nodes += len(heads)
print("total headings:", total_nodes)

bad = []
for i, l in enumerate(lines, 1):
    if "<" in l or ">" in l:
        bad.append((i, "html-ish", l[:80]))
    if "http" in l or "![" in l or "](" in l:
        bad.append((i, "link/image", l[:80]))
print("html/link issues:", bad[:10], "count", len(bad))

color_counts = collections.Counter()
color_lines = []
for i, l in enumerate(lines, 1):
    for c in ("red", "purple", "yellow", "orange", "green", "blue", "teal", "pink", "dark"):
        if "{" + c + "}" in l or "{" + c + "," in l:
            color_counts[c] += 1
            color_lines.append((i, c, l[:70]))
print("colors:", dict(color_counts))
for x in color_lines:
    print("  ", x)

long_titles = []
for i, l in enumerate(lines, 1):
    m = re.match(r"^(#{1,6})\s+(.*)$", l)
    if m:
        t = m.group(2)
        if "{" in t:
            t = re.sub(r"^\{[^}]*\}\s*", "", t)
        if len(t.split()) > 6:
            long_titles.append((i, len(t.split()), t))
print("titles >6 words:", long_titles[:10], "count", len(long_titles))