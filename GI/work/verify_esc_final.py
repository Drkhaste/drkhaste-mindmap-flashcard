# -*- coding: utf-8 -*-
import csv, os, re, sys, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-esophageal-diseases.csv")
topics = []
for line in open(os.path.join(BASE, "work", "esophageal-diseases.topics.txt"), encoding="utf-8"):
    m = re.match(r"^\d+\.\s*(.+?)\s*$", line)
    if m:
        topics.append(m.group(1))
print("topics from file:", len(topics))

raw = open(p, encoding="utf-8").read()
phys = raw.count("\n")
rows = list(csv.reader(open(p, encoding="utf-8", newline="")))
print("header:", rows[0], "exact:", rows[0] == ["topic","question","answer","starred"])
print("physical lines:", phys, "parsed rows:", len(rows), "match:", phys == len(rows))

data = rows[1:]
print("data rows:", len(data))
print("all 4 fields:", all(len(r) == 4 for r in data))
print("topics exact set:", set(r[0] for r in data) == set(topics))
print("missing:", [t for t in topics if t not in {r[0] for r in data}])
print("extra:", [t for t in {r[0] for r in data} if t not in topics])
c = collections.Counter(r[0] for r in data)
for t in topics:
    print(f"  {c[t]:3d}  {t}")
print("total:", sum(c.values()))
print("duplicate questions:", [q for q,n in collections.Counter(r[1] for r in data).items() if n > 1])
bad = [i for i,r in enumerate(data) if r[3] not in ("0","1")]
print("bad starred values:", bad)
print("starred:", collections.Counter(r[3] for r in data))

tatweel = "\u0640"
harakat = set("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656\u0657\u0658\u0659\u065A\u065B\u065C\u065D\u065E\u065F")
hits = []
for i, r in enumerate(data, start=2):
    for j, cell in enumerate(r):
        if tatweel in cell or any(ch in harakat for ch in cell):
            hits.append((i, j, cell[:80]))
print("tatweel/harakat hits:", len(hits), hits[:3])
html = re.compile(r"<[^>]{1,40}>|https?://|!\s*\[")
hits2 = [(i, cell[:80]) for i, r in enumerate(data, start=2) for cell in r if html.search(cell)]
print("html/url/markdown-image hits:", len(hits2), hits2[:3])
print("empty answers:", [i for i,r in enumerate(data, start=2) if not r[2].strip()])
print("question ends without ?:", [i for i,r in enumerate(data, start=2) if not r[1].rstrip().endswith("?")][:5])
print("answer sentences max > 4:", [i for i,r in enumerate(data, start=2) if len(re.findall(r"[.!?](?:\s|$)", r[2])) > 4][:5])
