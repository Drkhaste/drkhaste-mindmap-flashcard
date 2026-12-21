# -*- coding: utf-8 -*-
import csv, re
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
for ch in ["*", "#", "`", "_", "http", "<", ">"]:
    hits = [(i, j) for i, r in enumerate(rows, 2) for j, f in enumerate(r) if ch in f]
    print(repr(ch), len(hits), hits[:3])
print("--- sample rows ---")
for i in (1, 20, 60, 100, 146):
    print(i, rows[i-1][1][:80], "||", rows[i-1][2][:120])