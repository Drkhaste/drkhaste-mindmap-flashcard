# -*- coding: utf-8 -*-
import csv, os, re, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-esophageal-diseases.csv")
topics = []
for line in open(os.path.join(BASE, "work", "esophageal-diseases.topics.txt"), encoding="utf-8"):
    m = re.match(r"^\d+\.\s*(.+?)\s*$", line)
    if m:
        topics.append(m.group(1))

raw = open(p, encoding="utf-8").read()
rows = list(csv.reader(open(p, encoding="utf-8", newline="")))
data = rows[1:]
print("header exact:", rows[0] == ["topic", "question", "answer", "starred"])
print("physical lines == rows:", raw.count("\n") == len(rows))
print("data rows:", len(data))
print("all 4 fields:", all(len(r) == 4 for r in data))
print("topics exact:", set(r[0] for r in data) == set(topics))
print("per topic:")
c = collections.Counter(r[0] for r in data)
for t in topics:
    print(f"  {c[t]:3d}  {t}")
print("sum:", sum(c.values()))
print("duplicate questions:", [q for q, n in collections.Counter(r[1] for r in data).items() if n > 1])
print("starred:", collections.Counter(r[3] for r in data))

tatweel = "\u0640"
harakat = set("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656\u0657\u0658\u0659\u065A\u065B\u065C\u065D\u065E\u065F")
new = data[106:]
old = data[:106]
def hits(block):
    out = []
    for r in block:
        for cell in r:
            if tatweel in cell or any(ch in harakat for ch in cell):
                out.append(cell[:60])
    return out
print("fatha/tatweel in NEW rows:", len(hits(new)))
print("fatha/tatweel in OLD rows (pre-existing):", len(hits(old)))
print("examples old:", hits(old)[:3])

html = re.compile(r"<[^>]{1,40}>|https?://|!\s*\[")
print("html/url hits:", len([1 for r in data for cell in r if html.search(cell)]))
print("answers < 40 chars:", [r[1][:50] for r in data if len(r[2]) < 40])
print("questions not ending in ?/:", [r[1][:60] for r in data if not r[1].rstrip().endswith(("?", "؟"))])
