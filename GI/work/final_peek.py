# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
csv_path = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
rows = list(csv.reader(open(csv_path, encoding="utf-8")))

print("header:", rows[0])
print("rows:", len(rows) - 1)
for r in rows[1:4]:
    print("|", r[0][:35], "|", r[1][:70], "|", r[2][:90], "|", r[3])
print("...")
print("last:", rows[-1][1][:100])

mm = open(os.path.join(BASE, "mindmap-irritable-bowel-syndrome.md"), encoding="utf-8").read()
print("---- MM tail ----")
print("\n".join(mm.splitlines()[-10:]))
print("---- starts with ----")
print(repr(mm.splitlines()[0]))
