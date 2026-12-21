# -*- coding: utf-8 -*-
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"

def show(label, s):
    i = s.find("عل")
    print(label, [hex(ord(c)) for c in s[i:i + 6]], repr(s[i:i + 8]))

t = open(os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt"), encoding="utf-8").read()
show("topics:", t)

r = open(os.path.join(BASE, "work", "ibs_rows_3.py"), encoding="utf-8").read()
show("rows:", r)

mm = open(os.path.join(BASE, "mindmap-irritable-bowel-syndrome.md"), encoding="utf-8").read()
show("mm:", mm)
