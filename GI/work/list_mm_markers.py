# -*- coding: utf-8 -*-
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-acute-viral-hepatitis.md"
for i, l in enumerate(open(PATH, encoding="utf-8").read().splitlines(), 1):
    if l.startswith("### مبحث:") or l.startswith("--- نقشه:"):
        print(i, l)