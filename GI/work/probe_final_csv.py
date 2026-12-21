# -*- coding: utf-8 -*-
import csv, re
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
print("rows", len(rows))
print("literal backslash-u:", sum("\\u200c" in f for r in rows for f in r))
print("zwnj total:", sum(f.count("\u200c") for r in rows for f in r))
print("missing zwnj معمولا:", sum("معمولا" in f for r in rows for f in r))
print("missing zwnj بهتنهایی:", sum("بهتنهایی" in f for r in rows for f in r))
print("missing zwnj می بشه:", sum("می " in f.replace("\u200c", "") for r in rows for f in r))
print("--- sentences > 3 ---")
for i, r in enumerate(rows, 2):
    n = len(re.findall(r"[.!?]+(?:[\s\"]|$)", r[2]))
    if n > 3:
        print(i, n, r[2][:120])
print("--- question marks / empty ---")
print([i for i, r in enumerate(rows, 2) if not r[1].endswith("?") or not r[2].strip()])