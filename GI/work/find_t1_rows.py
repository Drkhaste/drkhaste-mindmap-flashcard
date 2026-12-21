# -*- coding: utf-8 -*-
import csv
p="/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv"
rows=list(csv.reader(open(p, encoding="utf-8", newline="")))
t1=[r for r in rows[1:] if r[0].startswith("علائم بیماری")]
print("T1 rows:", len(t1))
for i,r in enumerate(t1[:20],1):
    print(i, "|", r[1][:90])
