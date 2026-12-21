# -*- coding: utf-8 -*-
"""Final scan for non-Persian letter forms in both deliverables."""
import csv
import os
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
BAD = {"\u064a": "arabic yeh", "\u0643": "arabic kaf", "\u0649": "arabic alef maqsura",
       "\u0629": "arabic teh marbuta", "\u0626": "arabic yeh barree",
       "\u0624": "arabic alef hamza", "\u0625": "arabic alef hamza below"}

problems = []

for name in ["flashcards-irritable-bowel-syndrome.csv", "mindmap-irritable-bowel-syndrome.md"]:
    path = os.path.join(BASE, name)
    text = open(path, encoding="utf-8").read()
    for i, ln in enumerate(text.splitlines(), start=1):
        for ch, label in BAD.items():
            if ch in ln:
                j = ln.index(ch)
                problems.append(f"{name}:{i} {label} U+{ord(ch):04X} :: {ln[max(0, j-30):j+30]!r}")

print("non-persian letter hits:", len(problems))
for p in problems[:20]:
    print(" -", p)
sys.exit(1 if problems else 0)
