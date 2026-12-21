# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
path = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
rows = list(csv.reader(open(path, encoding="utf-8")))

bad = {"\u064a": "arabic yeh", "\u0643": "arabic kaf", "\u0629": "arabic teh marbuta",
       "\u0627": "arabic alef", "\u0645": "arabic meem", "\u062d": "arabic heh",
       "\u0631": "arabic reh", "\u0647": "arabic heh goal"}

for n, r in enumerate(rows[1:], start=2):
    for fld in r[1:3]:
        for ch, name in bad.items():
            if ch in fld:
                i = fld.index(ch)
                print(n, name, hex(ord(ch)), repr(fld[max(0, i - 25): i + 25]))
