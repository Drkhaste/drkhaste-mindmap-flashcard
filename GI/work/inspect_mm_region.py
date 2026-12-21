# -*- coding: utf-8 -*-
import re
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()
for start, end in ((225, 275), (335, 360)):
    print("=====", start, end)
    for i in range(start - 1, min(end, len(lines))):
        print(i + 1, repr(lines[i][:100]))
