# -*- coding: utf-8 -*-
import csv
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
rows = list(csv.reader(open(PATH, encoding="utf-8").read().splitlines()))
data = rows[1:]

shown = 0
for i, r in enumerate(data, start=2):
    for fi, field in enumerate((r[1], r[2])):
        for pos, ch in enumerate(field):
            o = ord(ch)
            if 0x064B <= o <= 0x0652 or o == 0x0640:
                print(f"line {i} field {fi} pos {pos} U+{o:04X}")
                print("  context:", repr(field[max(0, pos - 12): pos + 12]))
                print("  codepoints:", [f"U+{ord(c):04X}" for c in field[max(0, pos - 6): pos + 6]])
                shown += 1
                break
        if shown >= 6:
            break
    if shown >= 6:
        break
print("shown:", shown)