# -*- coding: utf-8 -*-
"""Combine the three row parts into the final flashcards CSV."""
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")
OUT = os.path.join(BASE, "flashcards-acute-liver-failure.csv")

rows = []
for name in ["alf_part1.csv", "alf_part2.csv", "alf_part3.csv"]:
    p = os.path.join("/home/drkhaste/.hermes/cache/scratch", name)
    with open(p, encoding="utf-8", newline="") as f:
        r = list(csv.reader(f))
    assert r[0] == ["topic", "question", "answer", "starred"], (name, r[0])
    rows.extend(r[1:])

assert all(len(x) == 4 for x in rows)
assert all(x[3] in ("0", "1") for x in rows)

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["topic", "question", "answer", "starred"])
    w.writerows(rows)

print("written", OUT, "rows", len(rows))