# -*- coding: utf-8 -*-
import csv, os, re, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")
CSV_PATH = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")

topics = []
for line in open(os.path.join(WORK, "gastrointestinal-cancers.topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith(("LESSON", "SOURCE", "COUNT")):
        continue
    if ". " in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

raw = open(CSV_PATH, encoding="utf-8").read()
rows = list(csv.reader(raw.splitlines()))
issues = []
print("header:", rows[0])
if rows[0] != ["topic", "question", "answer", "starred"]:
    issues.append("header wrong")

body = rows[1:]
print("total rows:", len(body))
counts = collections.Counter()
for i, r in enumerate(body, 2):
    if len(r) != 4:
        issues.append("row %d fields=%d" % (i, len(r)))
        continue
    counts[r[0]] += 1
    if r[3] not in ("0", "1"):
        issues.append("row %d starred=%r" % (i, r[3]))
    if len(r[1]) < 8 or len(r[2]) < 20:
        issues.append("row %d too short" % i)
    if r[0] not in topics:
        issues.append("row %d unknown topic: %r" % (i, r[0][:60]))

seen = {}
for i, r in enumerate(body, 2):
    if len(r) != 4:
        continue
    q = re.sub(r"\s+", " ", r[1]).strip().lower()
    if q in seen:
        issues.append("duplicate question row %d (first %d): %s" % (i, seen[q], q[:60]))
    seen[q] = i

print("topics:", len(topics))
for t in topics:
    print("  %2d  %s" % (counts.get(t, 0), t))
print("sum:", sum(counts.values()))

for name, seq in [("tatweel", "\u0640"), ("zero-width", "\u200b")]:
    if seq in raw:
        issues.append("contains %s" % name)
for ch in ["\u064b", "\u064c", "\u064d", "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"]:
    if ch in raw:
        issues.append("harakat U+%04X" % ord(ch))
if re.search(r"<[A-Za-z][^>]*>", raw):
    issues.append("HTML-like tag present")
if "\n" in raw.replace("\r\n", ""):
    pass

print("\nstarred:", sum(1 for r in body if len(r) == 4 and r[3] == "1"))
print("issues:", len(issues))
for x in issues[:40]:
    print("  !", x)
