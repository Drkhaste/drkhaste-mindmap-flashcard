# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work")
from esc_rows_7_11_a import ROWS_7_8
from esc_rows_9_11 import ROWS_9_11
print("T7/T8 rows:", len(ROWS_7_8))
print("T9-T11 rows:", len(ROWS_9_11))
print("total new:", len(ROWS_7_8) + len(ROWS_9_11))
f = "\u064b"
for name, rows in (("7_8", ROWS_7_8), ("9_11", ROWS_9_11)):
    for i, (t, q, a, s) in enumerate(rows, 1):
        if f in q or f in a:
            print("fatha in", name, i, q[:50])
