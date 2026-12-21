# -*- coding: utf-8 -*-
import importlib.util
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"


def load(p, n):
    spec = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


rows = load(os.path.join(BASE, "work", "ibs_rows_3.py"), "r3")
t = open(os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt"), encoding="utf-8").read()
line = [l for l in t.splitlines() if l.startswith("11.")][0]
title = line.split(". ", 1)[1]
print("T11 from rows:", repr(rows.T11))
print("T11 from file:", repr(title))
print("equal:", rows.T11 == title)
print("hex rows:", [hex(ord(c)) for c in rows.T11[-14:]])
print("hex file:", [hex(ord(c)) for c in title[-14:]])
