# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"

topics = []
for line in open(os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt"), encoding="utf-8"):
    line = line.strip()
    if line and line[0].isdigit() and ". " in line[:6]:
        topics.append(line.split(". ", 1)[1])

rows = list(csv.reader(open(os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv"), encoding="utf-8")))
print("header ok:", rows[0] == ["topic", "question", "answer", "starred"])

bad = 0
for n, r in enumerate(rows[1:], start=2):
    if r[0] not in topics:
        print("TOPIC MISMATCH line", n, repr(r[0]))
        bad += 1
    for fld in (r[1], r[2]):
        if "\u0626" in fld:
            print("ARABIC YE in q/a line", n)
            bad += 1
print("problems:", bad)
print("topic 11 exact:", repr(rows[121][0]) == repr(topics[10]))
print("has U+0626 in topic11:", "\u0626" in rows[121][0])
