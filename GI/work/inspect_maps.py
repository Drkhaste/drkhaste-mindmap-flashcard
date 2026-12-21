# -*- coding: utf-8 -*-
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()
print("total lines:", len(lines))
for i, l in enumerate(lines, 1):
    if l.startswith("--- نقشه:"):
        print("MAP at", i, "|", l[:80])
print()
print("around 115-130:")
for i in range(112, 132):
    print(i + 1, repr(lines[i][:100]))
