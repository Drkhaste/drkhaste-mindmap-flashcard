# -*- coding: utf-8 -*-
import csv, io, os, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
SRC = os.path.join(BASE, "flashcards-esophageal-diseases.csv")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from esc_rows_7_11_a import ROWS_7_8
from esc_rows_9_11 import ROWS_9_11

new_rows = list(ROWS_7_8) + list(ROWS_9_11)

raw = open(SRC, encoding="utf-8").read()
lines = [l for l in raw.split("\n") if l.strip() != ""]
print("existing data lines:", len(lines))
existing = list(csv.reader(lines))
assert all(len(r) == 4 for r in existing), "existing row field count bad"
print("existing rows parsed:", len(existing))

buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
for topic, q, a, star in new_rows:
    assert len(q) > 10 and len(a) > 20, (q[:40], len(a))
    assert star in (0, 1)
    w.writerow([topic, q, a, star])
new_block = buf.getvalue()

tmp = SRC + ".tmp"
with open(tmp, "w", encoding="utf-8", newline="") as f:
    f.write("topic,question,answer,starred\n")
    f.write("\n".join(lines) + "\n")
    f.write(new_block)

rows = list(csv.reader(open(tmp, encoding="utf-8", newline="")))
assert rows[0] == ["topic", "question", "answer", "starred"], rows[0]
print("new total data rows:", len(rows) - 1)
print("first 105 identical to old:", rows[1:106] == existing)
print("new rows:", len(rows) - 1 - 105)
os.replace(tmp, SRC)
print("written")
