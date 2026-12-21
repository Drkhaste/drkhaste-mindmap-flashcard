# -*- coding: utf-8 -*-
import importlib.util, os, unicodedata

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"


def load(p, n):
    spec = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.ROWS


rows = (load(os.path.join(BASE, "work", "ibs_rows_1.py"), "a")
        + load(os.path.join(BASE, "work", "ibs_rows_2.py"), "b")
        + load(os.path.join(BASE, "work", "ibs_rows_3.py"), "c"))

for i, (t, q, a, s) in enumerate(rows, 1):
    for fld in (q, a):
        for idx, ch in enumerate(fld):
            if ch in ("\u0640",) or "\u064b" <= ch <= "\u065f" or ch == "\u0670":
                print(i, hex(ord(ch)), unicodedata.name(ch, "?"), "|",
                      repr(fld[max(0, idx - 20): idx + 20]))
