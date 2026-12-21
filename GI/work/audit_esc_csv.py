# -*- coding: utf-8 -*-
import csv, collections, os
p="/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv"
rows=list(csv.reader(open(p, encoding="utf-8", newline="")))
print("total:", len(rows), "header:", rows[0])
data=rows[1:]
print("data:", len(data))
c=collections.Counter(r[0] for r in data)
for k,v in c.items(): print(v, repr(k))
print("last 3 data rows:")
for r in data[-3:]: print(r[:2], r[3])
print("duplicated questions:", [q for q,n in collections.Counter(r[1] for r in data).items() if n>1][:5])
print("bad field counts:", [i for i,r in enumerate(data) if len(r)!=4])
print("starred counts:", collections.Counter(r[3] for r in data))
print("file tail repr:", repr(open(p, encoding='utf-8').read()[-200:]))
