# -*- coding: utf-8 -*-
import csv, os, re, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")
raw = open(CSV_PATH, encoding="utf-8").read()

print("tatweel count:", raw.count("\u0640"))
print("U+064B count:", raw.count("\u064b"))
for m in re.finditer("\u064b", raw):
    print("context:", repr(raw[max(0, m.start()-80):m.start()+80]))
    break

rows = list(csv.reader(raw.splitlines()))
print("n rows", len(rows))
print("field count dist", collections.Counter(len(r) for r in rows))
print("starred dist", collections.Counter(r[3] if len(r) > 3 else "??" for r in rows[1:]))
