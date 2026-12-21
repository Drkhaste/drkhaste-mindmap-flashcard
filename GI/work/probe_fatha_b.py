# -*- coding: utf-8 -*-
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/esc_rows_9_11.py"
txt = open(p, encoding="utf-8").read()
i = 0
while True:
    j = txt.find("\u064b", i)
    if j < 0: break
    print(repr(txt[j-30:j+30]))
    i = j + 1
