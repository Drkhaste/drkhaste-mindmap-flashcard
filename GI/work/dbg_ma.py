# -*- coding: utf-8 -*-
import csv
import os
import unicodedata

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
rows = list(csv.reader(open(PATH, encoding="utf-8").read().splitlines()))
data = rows[1:]

# duplicate question
from collections import Counter
c = Counter(r[1] for r in data)
dups = [q for q, n in c.items() if n > 1]
print("DUPS:", len(dups))
for q in dups:
    for i, r in enumerate(data, start=2):
        if r[1] == q:
            print(f"  line {i} topic={r[0][:40]!r} starred={r[3]}")

# harakat inspection
print("\nHARAKAT CONTEXTS:")
n = 0
for i, r in enumerate(data, start=2):
    for field in (r[1], r[2]):
        for ch in field:
            o = ord(ch)
            if 0x064B <= o <= 0x0652 or o == 0x0640:
                print(f"  line {i} U+{o:04X} {unicodedata.name(ch,'?')} context: ...{field[max(0, field.find(ch)-25):field.find(ch)+25]!r}...")
                n += 1
                break
        if n > 12:
            break
    if n > 12:
        break

print("\nSTARRED BY TOPIC:")
tc = Counter(r[0] for r in data if r[3] == "1")
print(dict(tc))