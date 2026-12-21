# -*- coding: utf-8 -*-
P = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/mm_vh_p1.md"
for i, l in enumerate(open(P, encoding="utf-8").read().splitlines(), 1):
    if 15 <= i <= 30:
        print(i, repr(l))