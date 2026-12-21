# -*- coding: utf-8 -*-
"""Append topics 8-10 rows to the malabsorption flashcards CSV."""
import csv
import io
import os
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
sys.path.insert(0, os.path.join(BASE, "work"))
import ma_rows_8_10 as rows

with open(CSV_PATH, encoding="utf-8", newline="") as f:
    text = f.read()

if not text.endswith("\n"):
    text += "\n"

buf = io.StringIO()
writer = csv.writer(buf, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
for row in rows.ROWS_8_10:
    writer.writerow(row)
new_text = text + buf.getvalue()

with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(new_text)

print("appended rows:", len(rows.ROWS_8_10))
print("file chars:", len(new_text))