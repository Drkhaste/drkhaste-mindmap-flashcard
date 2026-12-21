#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv, os, sys, importlib.util

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PARTS = os.path.join(BASE, "work", "parts")

topics = []
for line in open(os.path.join(BASE, "work", "gi-bleeding.topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith("LESSON") or line.startswith("SOURCE") or line.startswith("COUNT"):
        continue
    if "." in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

rows = []
for i in range(1, 13):
    path = os.path.join(PARTS, "t%02d.py" % i)
    spec = importlib.util.spec_from_file_location("t%02d" % i, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for q, a, s in mod.ROWS:
        rows.append((mod.T, q, a, str(s)))

out = os.path.join(BASE, "flashcards-gi-bleeding.csv")
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerow(["topic", "question", "answer", "starred"])
    for r in rows:
        w.writerow(r)

print("topics:", len(topics))
print("rows:", len(rows))
print("starred:", sum(1 for r in rows if r[3] == "1"))