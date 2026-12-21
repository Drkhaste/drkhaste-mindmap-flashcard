# -*- coding: utf-8 -*-
"""Reset the malabsorption CSV to the original 94 rows, then append the final 8-10 rows."""
import csv
import io
import os
import sys

DIACRITICS = dict.fromkeys(range(0x064B, 0x0653), None) | {0x0640: None, 0x0670: None}


def clean(s):
    return s.translate(DIACRITICS)

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
sys.path.insert(0, os.path.join(BASE, "work"))
import ma_rows_8_10 as rows

with open(CSV_PATH, encoding="utf-8", newline="") as f:
    text = f.read()

lines = text.splitlines()
marker = next(i for i, ln in enumerate(lines) if ln.split(",", 1)[0] == rows.T8)
head = "\n".join(lines[:marker]) + "\n"

buf = io.StringIO()
writer = csv.writer(buf, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
for row in rows.ROWS_8_10:
    writer.writerow((row[0], clean(row[1]), clean(row[2]), row[3]))

with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(head + buf.getvalue())

print("kept original lines:", marker + 1)
print("new rows:", len(rows.ROWS_8_10))