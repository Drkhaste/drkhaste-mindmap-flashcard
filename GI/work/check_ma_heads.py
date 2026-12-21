# -*- coding: utf-8 -*-
import re

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-malabsorption-gi-disorders.md"
lines = open(p, encoding="utf-8").read().splitlines()

long_heads = []
type_tags = 0
for i, ln in enumerate(lines, 1):
    m = re.match(r"^(#{1,6})\s+(.*)$", ln)
    if not m:
        continue
    title = re.sub(r"^\{[^}]*\}\s*", "", m.group(2))
    if "{type:" in title:
        type_tags += 1
    words = len(title.split())
    if words > 7:
        long_heads.append((i, len(title.split()), title))

print("long headings (>7 words):", len(long_heads))
for x in long_heads:
    print("  ", x)
print("type tags:", type_tags)
print("lines:", len(lines))
print("chars:", len(open(p, encoding="utf-8").read()))
print("last line:", repr(lines[-1][:120]))