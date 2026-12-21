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

print("topics[10] hex tail:", [hex(ord(c)) for c in topics[10][-12:]])
print("last row topic:", repr(rows[-1][0]))
print("last row topic hex:", [hex(ord(c)) for c in rows[-1][0][-12:]])
print("equal:", rows[-1][0] == topics[10])

seen = []
for r in rows[1:]:
    if r[0] not in seen:
        seen.append(r[0])
print("distinct topics:", len(seen))
for s in seen[-2:]:
    print("  ", repr(s[-14:]))
