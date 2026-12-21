# -*- coding: utf-8 -*-
import re
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()

def level(h): return len(h) - len(h.lstrip("#"))

# map 2 starts at line 120
start = 120
end = len(lines)
for j in range(start - 1, len(lines)):
    if lines[j].startswith("--- نقشه:") or lines[j].startswith("### مبحث:"):
        end = j
        break
block = lines[start - 1:end]
heads = [(i, h) for i, h in enumerate(block, start) if re.match(r"^#{1,6}\s", h)]
branches = [(i, h) for i, h in heads if level(h) == 2]
print("branches:", len(branches))
for b_i, (pos, br) in enumerate(branches):
    endb = branches[b_i + 1][0] if b_i + 1 < len(branches) else len(block)
    children = [h for j, h in heads if pos < j < endb and level(h) == 3]
    print(b_i, pos, br[:50], "->", len(children))
    for c in children[:6]:
        print("     ", c[:70])
