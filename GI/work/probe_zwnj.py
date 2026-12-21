# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0, "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work")
import vh_rows_a as a, vh_rows_b as b, vh_rows_c as c
for name in ["ROWS_T1", "ROWS_T2", "ROWS_T3", "ROWS_T4", "ROWS_T5", "ROWS_T6", "ROWS_T7", "ROWS_T8", "ROWS_T9", "ROWS_T10"]:
    mod = {"ROWS_T1": a, "ROWS_T2": a, "ROWS_T3": a, "ROWS_T4": b, "ROWS_T5": b, "ROWS_T6": b, "ROWS_T7": c, "ROWS_T8": c, "ROWS_T9": c, "ROWS_T10": c}[name]
    z = sum(str(x).count("\u200c") for x in getattr(mod, name))
    print(name, "zwnj", z, "rows", len(getattr(mod, name)))
print("--- row 49 source ---")
for r in a.ROWS_T3:
    if r[1].startswith("پیشگیری از HAV"):
        print(repr(r[2][:400]))
        break