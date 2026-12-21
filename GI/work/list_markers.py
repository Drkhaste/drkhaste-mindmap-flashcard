# -*- coding: utf-8 -*-
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()
print("total lines:", len(lines))
for i, l in enumerate(lines, 1):
    if l.startswith("### مبحث:") or l.startswith("--- نقشه:"):
        print(i, l[:90])
