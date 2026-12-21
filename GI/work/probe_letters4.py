# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
path = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
rows = list(csv.reader(open(path, encoding="utf-8")))

r = rows[3]
print("row3 q:", r[1][:80])
print("row3 a:", r[2][:80])
for fld in r[1:3]:
    for i, ch in enumerate(fld):
        if ord(ch) == 0x626:
            print("idx", i, repr(ch), repr(fld[i - 8:i + 8]))
