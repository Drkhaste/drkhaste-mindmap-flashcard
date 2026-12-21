# -*- coding: utf-8 -*-
import csv
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
print("arabic yeh:", sum("\u064a" in f or "\u0649" in f for r in rows for f in r))
print("arabic kaf:", sum("\u0643" in f for r in rows for f in r))
print("teh marbuta:", sum("\u0629" in f for r in rows for f in r))
print("--- starred ---")
for i, r in enumerate(rows, 2):
    if r[3] == "1":
        print(i, r[1][:110])
print("--- sentences ---")
import re
for i, r in enumerate(rows, 2):
    n = len(re.findall(r"[.!?]+(?:[\s\"]|$)", r[2]))
    if n > 3:
        print(i, n, r[2][:80])