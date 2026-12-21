# -*- coding: utf-8 -*-
import csv, unicodedata
p="/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv"
rows=list(csv.reader(open(p, encoding="utf-8", newline="")))
tatweel="\u0640"
harakat=set("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656\u0657\u0658\u0659\u065A\u065B\u065C\u065D\u065E\u065F")
print("tatweel char:", repr(tatweel), hex(ord(tatweel)))
print("harakat:", [hex(ord(c)) for c in sorted(harakat)])
found=0
for i,r in enumerate(rows[1:], start=2):
    for j,cell in enumerate(r):
        for ch in cell:
            if ch==tatweel or ch in harakat:
                print("row",i,"col",j,"char",repr(ch),hex(ord(ch)),unicodedata.name(ch,"?"))
                print("  context:", repr(cell[max(0,cell.find(ch)-25):cell.find(ch)+25]))
                found+=1
                break
        if found>8: break
    if found>8: break
print("total flagged rows sample:", found)
# row 95 check
print("row95:", rows[95][1][:100])
print("sentences:", rows[95][2].count("."), rows[95][2].count("؟"), rows[95][2].count("!"))
