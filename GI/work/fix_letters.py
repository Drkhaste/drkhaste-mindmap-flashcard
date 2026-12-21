# -*- coding: utf-8 -*-
"""Replace Arabic ye-barree (U+0626) with Persian ye (U+06CC) in sources."""
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
files = [
    "work/ibs_rows_1.py", "work/ibs_rows_2.py", "work/ibs_rows_3.py",
    "work/parts/ibs_mm_1.md", "work/parts/ibs_mm_2.md",
    "work/parts/ibs_mm_3.md", "work/parts/ibs_mm_4.md",
]

total = 0
for f in files:
    p = os.path.join(BASE, f)
    s = open(p, encoding="utf-8").read()
    n = s.count("\u0626")
    if n:
        s = s.replace("\u0626", "\u06cc")
        open(p, "w", encoding="utf-8").write(s)
    print(f, "replaced:", n)
    total += n
print("total:", total)
