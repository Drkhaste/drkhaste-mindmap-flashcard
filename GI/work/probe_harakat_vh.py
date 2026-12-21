# -*- coding: utf-8 -*-
import csv, re, collections
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
hits = collections.Counter()
examples = {}
for i, r in enumerate(rows, 2):
    for field in r:
        for ch in field:
            if re.search(r"[\u064b-\u065f\u0670]", ch):
                hits[hex(ord(ch))] += 1
                examples.setdefault(hex(ord(ch)), (i, field[max(0, field.find(ch)-20):field.find(ch)+20]))
print(hits)
for k, v in examples.items():
    print(k, repr(v))