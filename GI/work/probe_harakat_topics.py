# -*- coding: utf-8 -*-
import csv, collections
p="/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv"
rows=list(csv.reader(open(p, encoding="utf-8", newline="")))
tatweel="\u0640"
harakat=set("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656\u0657\u0658\u0659\u065A\u065B\u065C\u065D\u065E\u065F")
per=collections.Counter(); examples={}
for i,r in enumerate(rows[1:], start=2):
    for j,cell in enumerate(r):
        if tatweel in cell or any(ch in harakat for ch in cell):
            per[r[0]] += 1
            examples.setdefault(r[0], (i, j, repr(cell[:60])))
print("rows with diacritics by topic:")
for k,v in per.items(): print(v, "|", k, "|", examples[k])
new_topics = {r[0] for r in rows[1:] if int(r[0].split()[0]) > 6} if False else set()
print("total flagged rows:", sum(per.values()))
