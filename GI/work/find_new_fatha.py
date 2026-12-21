# -*- coding: utf-8 -*-
import csv
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv"
rows = list(csv.reader(open(p, encoding="utf-8", newline="")))
new = rows[1:][106:]
harakat = set("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656\u0657\u0658\u0659\u065A\u065B\u065C\u065D\u065E\u065F")
for r in new:
    for cell in r[:2]:
        for ch in cell:
            if ch in harakat:
                print(repr(cell[:120]))
