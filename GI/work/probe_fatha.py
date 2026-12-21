# -*- coding: utf-8 -*-
import io
for p in ["/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/esc_rows_7_11_a.py",
          "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/esc_rows_9_11.py"]:
    txt = open(p, encoding="utf-8").read()
    print("==", p.split("/")[-1])
    i = 0
    while True:
        j = txt.find("\u064b", i)
        if j < 0: break
        print(repr(txt[max(0, j-40):j+20]))
        i = j + 1
