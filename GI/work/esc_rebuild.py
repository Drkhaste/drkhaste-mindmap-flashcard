# -*- coding: utf-8 -*-
import csv, io, os, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
SRC = os.path.join(BASE, "flashcards-esophageal-diseases.csv")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from esc_rows_7_11_a import ROWS_7_8
from esc_rows_9_11 import ROWS_9_11

raw = open(SRC, encoding="utf-8").read()
lines = raw.split("\n")
if lines and lines[-1] == "":
    lines = lines[:-1]
print("physical lines:", len(lines))
old_lines = lines[1:107]
print("old data lines kept:", len(old_lines))
assert all(len(r) == 4 for r in csv.reader(old_lines))

new_rows = list(ROWS_7_8) + list(ROWS_9_11)
print("new rows:", len(new_rows))

buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
for topic, q, a, star in new_rows:
    w.writerow([topic, q, a, star])

tmp = SRC + ".tmp"
with open(tmp, "w", encoding="utf-8", newline="") as f:
    f.write("topic,question,answer,starred\n")
    f.write("\n".join(old_lines) + "\n")
    f.write(buf.getvalue())

out = list(csv.reader(open(tmp, encoding="utf-8", newline="")))
assert out[0] == ["topic", "question", "answer", "starred"]
print("total data rows:", len(out) - 1)
print("old first 106 identical:", out[1:107] == [list(r) for r in csv.reader(old_lines)])
os.replace(tmp, SRC)
print("rewritten")
