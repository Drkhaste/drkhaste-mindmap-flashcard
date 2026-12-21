# -*- coding: utf-8 -*-
import importlib.util, os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"


def load(p, n):
    spec = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.ROWS


rows = (load(os.path.join(BASE, "work", "ibs_rows_1.py"), "a")
        + load(os.path.join(BASE, "work", "ibs_rows_2.py"), "b")
        + load(os.path.join(BASE, "work", "ibs_rows_3.py"), "c"))

bad = {"\u0640": "tatweel", "\u064b": "fathatan", "\u0650": "kasra",
       "\u0651": "shadda", "\u064e": "damma", "\u064f": "sukun"}

for i, (t, q, a, s) in enumerate(rows, 1):
    for fld in (q, a):
        for ch, name in bad.items():
            if ch in fld:
                idx = fld.index(ch)
                print(i, name, hex(ord(ch)), repr(fld[max(0, idx - 30): idx + 30]))
