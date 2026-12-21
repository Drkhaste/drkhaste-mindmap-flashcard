# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
path = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
rows = list(csv.reader(open(path, encoding="utf-8")))

r = rows[4]
for fld in r[1:3]:
    for i, ch in enumerate(fld):
        if ord(ch) == 0x626:
            print("idx", i, "char", repr(ch), "ctx", repr(fld[i - 5:i + 6]))
            print("neighbors:", [hex(ord(c)) for c in fld[i - 3:i + 4]])
