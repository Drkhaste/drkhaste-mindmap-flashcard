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

for i, (t, q, a, s) in enumerate(rows, 1):
    if s == 1:
        print(i, "|", q)
