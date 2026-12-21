# -*- coding: utf-8 -*-
import os, re

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "mindmap-gastrointestinal-cancers.md")
lines = open(p, encoding="utf-8").read().splitlines()

out = []
for l in lines:
    if l.strip() == "---":
        continue
    out.append(l)

# collapse 3+ blank lines into one
clean = []
blank = 0
for l in out:
    if l.strip() == "":
        blank += 1
        if blank > 1:
            continue
    else:
        blank = 0
    clean.append(l)

# ensure no leading/trailing blanks
while clean and clean[0].strip() == "":
    clean.pop(0)
while clean and clean[-1].strip() == "":
    clean.pop()

open(p, "w", encoding="utf-8").write("\n".join(clean) + "\n")
print("lines now", len(clean))
print("stray --- :", [i + 1 for i, l in enumerate(clean) if l.startswith("---") and not l.startswith("--- نقشه:")])
