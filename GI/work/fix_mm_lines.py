# -*- coding: utf-8 -*-
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "mindmap-gastrointestinal-cancers.md")
lines = open(p, encoding="utf-8").read().splitlines(keepends=True)

drop = {157, 264, 398, 519, 674, 749}
out = []
i = 1
while i <= len(lines):
    if i in drop:
        i += 1
        if i <= len(lines) and lines[i - 1].strip() == "":
            i += 1
        continue
    out.append(lines[i - 1])
    i += 1

open(p, "w", encoding="utf-8").write("".join(out))
print("done lines", len(out))
