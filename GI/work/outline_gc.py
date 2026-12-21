# -*- coding: utf-8 -*-
import os, re

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "mindmap-gastrointestinal-cancers.md")
lines = open(p, encoding="utf-8").read().splitlines()

for i, l in enumerate(lines, 1):
    if l.startswith("### مبحث:") or l.startswith("--- نقشه:") or l.startswith("# "):
        print("%4d  %s" % (i, l[:110]))
