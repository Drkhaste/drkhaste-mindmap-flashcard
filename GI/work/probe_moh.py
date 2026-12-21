# -*- coding: utf-8 -*-
import csv
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
n = 0
for i, r in enumerate(rows, 2):
    for f in r:
        p = f.find("معمولا")
        while p != -1:
            n += 1
            if n < 8:
                print(i, repr(f[max(0, p-25):p+35]))
            p = f.find("معمولا", p + 1)
print("total", n)