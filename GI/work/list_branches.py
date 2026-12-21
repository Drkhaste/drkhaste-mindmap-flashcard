# -*- coding: utf-8 -*-
import os
import re

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/parts"
for fn in ["ibs_mm_1.md", "ibs_mm_2.md", "ibs_mm_3.md", "ibs_mm_4.md"]:
    print("==", fn)
    lines = open(os.path.join(BASE, fn), encoding="utf-8").read().splitlines()
    for i, ln in enumerate(lines, start=1):
        if re.match(r"^## (?![#])", ln):
            print(i, ln)
