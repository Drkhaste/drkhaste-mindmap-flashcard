# -*- coding: utf-8 -*-
import re
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()
def level(h): return len(h) - len(h.lstrip("#"))
maps = [i for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")] + [len(lines) + 1]
for mi in range(len(maps) - 1):
    start, end = maps[mi], maps[mi + 1] - 1
    block = lines[start - 1:end]
    heads = [(j, h) for j, h in enumerate(block, start) if re.match(r"^#{1,6}\s", h)]
    branches = [(j, h) for j, h in heads if level(h) == 2]
    for b_i, (pos, br) in enumerate(branches):
        endb = branches[b_i + 1][0] if b_i + 1 < len(branches) else start + len(block)
        children = [h for j, h in heads if pos < j < endb and level(h) == 3]
        if len(children) < 2:
            print(mi + 1, pos, len(children), "|", br[:80])
