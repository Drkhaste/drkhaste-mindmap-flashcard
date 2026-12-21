# -*- coding: utf-8 -*-
import csv
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
f = rows[1][2]
i = f.find("رشته")
print(repr(f[i-5:i+20]))
print([hex(ord(ch)) for ch in f[i-5:i+20]])
import sys
sys.path.insert(0, "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work")
import vh_build_csv as v
print("clean:", repr(v.clean("تک\\u200cرشته")))
print("clean2:", repr(v.clean("تک\\\\u200cرشته")))