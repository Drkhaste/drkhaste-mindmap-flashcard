# -*- coding: utf-8 -*-
import csv
import os
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
MM_PATH = os.path.join(BASE, "mindmap-malabsorption-gi-disorders.csv".replace(".csv", ".md"))

rows = list(csv.reader(open(CSV_PATH, encoding="utf-8").read().splitlines()))
data = rows[1:]
print("rows:", len(data))
print("all 4 fields:", all(len(r) == 4 for r in data))
print("ascii quotes in fields:", sum(1 for r in data for f in r if '"' in f))
print("newlines in fields:", sum(1 for r in data for f in r if "\n" in f))

new_topics = {
    "نقش بیوپسی روده کوچک در تشخیص بیماری‌های سوء جذب",
    "بیماری سلیاک (Celiac Disease)",
    "الگوریتم جامع و عملی برخورد با سوء جذب",
}
from collections import Counter
c = Counter(r[0] for r in data if r[0] in new_topics)
print("new-topic rows:", dict(c), "sum:", sum(c.values()))
print("starred in new topics:", sum(1 for r in data if r[0] in new_topics and r[3] == "1"))
print("starred overall:", sum(1 for r in data if r[3] == "1"))

mm = open(MM_PATH, encoding="utf-8").read()
mlines = mm.splitlines()
print("\nmm first line:", repr(mlines[0]))
print("mm last line:", repr(mlines[-1][:100]))
print("mm starts with marker:", mlines[0].startswith("### مبحث:"))
print("mm no preamble:", mlines[0].startswith("### مبحث:"))
print("mm ends with content:", not mlines[-1].startswith("### مبحث:"))