# -*- coding: utf-8 -*-
import collections

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-malabsorption-gi-disorders.md"
lines = open(p, encoding="utf-8").read().splitlines()
markers = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("### مبحث:")]
maps = [i for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")]
print("markers", len(markers), "maps", len(maps))
cnt = collections.Counter()
for m in maps:
    prev = [x for x in markers if x[0] < m]
    cnt[prev[-1][1][:45] if prev else "NO MARKER"] += 1
for k, v in cnt.items():
    print(v, k)