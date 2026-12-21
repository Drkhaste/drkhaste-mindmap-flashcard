# -*- coding: utf-8 -*-
import csv
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
for i in (49,):
    print(i, rows[i-2])
print("--- first 3 lines raw ---")
print(open(PATH, encoding="utf-8").read().splitlines()[:3])
print("--- any field with leading/trailing space ---")
print([(i, j) for i, r in enumerate(rows, 2) for j, f in enumerate(r) if f != f.strip()])