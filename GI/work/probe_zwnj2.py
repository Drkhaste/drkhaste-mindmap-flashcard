# -*- coding: utf-8 -*-
import csv, re
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
pats = ["می ", "نمی ", "معمولا ", "ها ", "های ", "تر ", "تری "]
for p in pats:
    hits = [(i, r[1][:60], r[2][max(0, r[2].find(p)-30):r[2].find(p)+40]) for i, r in enumerate(rows, 2) if p in r[1] or p in r[2]]
    print(p, len(hits))
    for h in hits[:5]:
        print("   ", h)