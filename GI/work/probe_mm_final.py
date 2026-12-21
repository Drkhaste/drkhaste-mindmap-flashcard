# -*- coding: utf-8 -*-
import re
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-acute-viral-hepatitis.md"
lines = open(PATH, encoding="utf-8").read().splitlines()
print("FIRST:", lines[0])
print("LAST:", lines[-1])
print("lines:", len(lines))
print("blank last:", lines[-1] == "")
print("long titles:")
for i, l in enumerate(lines, 1):
    m = re.match(r"^(#{1,6})\s+(.*)$", l)
    if m:
        t = re.sub(r"^\{[^}]*\}\s*", "", m.group(2))
        if len(t.split()) > 6:
            print(" ", i, len(t.split()), t)
print("topic markers:", sum(1 for l in lines if l.startswith("### مبحث:")))
print("maps:", sum(1 for l in lines if l.startswith("--- نقشه:")))
print("h1:", sum(1 for l in lines if re.match(r"^# ", l) and not l.startswith("## ")))
print("h2:", sum(1 for l in lines if l.startswith("## ")))
print("h3:", sum(1 for l in lines if l.startswith("### ")))