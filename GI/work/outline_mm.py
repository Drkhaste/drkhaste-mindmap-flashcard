# -*- coding: utf-8 -*-
import re
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-acute-viral-hepatitis.md"
for i, l in enumerate(open(PATH, encoding="utf-8").read().splitlines(), 1):
    if re.match(r"^(#{1,6})\s", l) or l.startswith("--- نقشه:"):
        print(f"{i:4} {l[:95]}")