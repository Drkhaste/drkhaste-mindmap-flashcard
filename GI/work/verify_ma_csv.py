# -*- coding: utf-8 -*-
"""Verify the malabsorption flashcards CSV."""
import csv
import os
import re
import sys
import collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PATH = os.path.join(BASE, "flashcards-malabsorption-gi-disorders.csv")
TOPICS_PATH = os.path.join(BASE, "work", "malabsorption-gi-disorders.topics.txt")

expected_titles = []
with open(TOPICS_PATH, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^\d+\.\s+(.+)$", line.strip())
        if m:
            expected_titles.append(m.group(1))

raw = open(PATH, encoding="utf-8").read()
problems = []

rows = list(csv.reader(raw.splitlines()))
header = rows[0]
if header != ["topic", "question", "answer", "starred"]:
    problems.append(f"bad header: {header}")

data = rows[1:]
for i, row in enumerate(data, start=2):
    if len(row) != 4:
        problems.append(f"line {i}: {len(row)} fields: {row[:1]}")
    if row[3] not in ("0", "1"):
        problems.append(f"line {i}: bad starred {row[3]!r}")
    if not row[0].strip() or not row[1].strip() or not row[2].strip():
        problems.append(f"line {i}: empty field")

topics = collections.Counter(r[0] for r in data if len(r) == 4)
print("total rows:", len(data))
print("header:", header)
print("topics found:", len(topics))
for t in expected_titles:
    print(f"  {topics.get(t, 0):3d}  {t}")
print("extra topics:", [t for t in topics if t not in expected_titles])
print("missing topics:", [t for t in expected_titles if t not in topics])
print("sum:", sum(topics.values()))

qs = [r[1] for r in data if len(r) == 4]
dups = [q for q, n in collections.Counter(qs).items() if n > 1]
print("duplicate questions:", len(dups))
for q in dups[:5]:
    print("  DUP:", q[:80])

def bad_chars(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o == 0x0640:
            out.append("tatweel")
        elif 0x064B <= o <= 0x0652:
            out.append(f"harakat U+{o:04X}")
        elif 0x0670 == o:
            out.append("superscript hamza")
    return out

bad = [(i + 2, c) for i, r in enumerate(data) if len(r) == 4 for c in bad_chars(r[1] + r[2])]
print("tatweel/harakat cells:", len(bad))
new_titles = set()
for t in ("نقش بیوپسی روده کوچک", "بیماری سلیاک", "الگوریتم جامع"):
    new_titles.add(t)
new_rows = [r for r in data if len(r) == 4 and any(r[0].startswith(x) for x in new_titles)]
print("new topic rows:", len(new_rows))
print("diacritics in new rows:", sum(1 for r in new_rows for c in bad_chars(r[1] + r[2])))
from collections import Counter as _C
print("diacritics by topic:", dict(_C(r[0] for r in data if len(r) == 4 and bad_chars(r[1] + r[2]))))
for i, c in bad[:10]:
    print("  ", i, c)

html = re.findall(r"<[a-zA-Z/][^>]{0,40}>", raw)
print("html tags:", len(html))
if html:
    print("  ", html[:5])

stars = sum(1 for r in data if len(r) == 4 and r[3] == "1")
print("starred rows:", stars, "of", len(data))
print("lines with CR:", raw.count("\r"))
print("ends with newline:", raw.endswith("\n"))
print("size:", os.path.getsize(PATH))

if problems:
    print("PROBLEMS:", len(problems))
    for p in problems[:30]:
        print(" -", p)
    sys.exit(1)
print("CSV BASIC CHECKS PASSED")