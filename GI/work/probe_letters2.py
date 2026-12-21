# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
path = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
rows = list(csv.reader(open(path, encoding="utf-8")))

targets = {"\u0626", "\u0624", "\u064a", "\u0643", "\u0629"}

for n, r in enumerate(rows[1:], start=2):
    for fld in r[1:3]:
        for i, ch in enumerate(fld):
            if ch in targets:
                print(n, hex(ord(ch)), repr(fld[max(0, i - 12): i + 12]))
