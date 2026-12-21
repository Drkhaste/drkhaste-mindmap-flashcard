# -*- coding: utf-8 -*-
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
path = os.path.join(BASE, "mindmap-irritable-bowel-syndrome.md")
lines = open(path, encoding="utf-8").read().splitlines()

for i, ln in enumerate(lines, start=1):
    if "مثال" in ln and ln.startswith("#"):
        print("IDX", i, repr(ln))
        for j in range(max(0, i - 4), min(len(lines), i + 6)):
            print(j + 1, repr(lines[j]))
        print("---")
