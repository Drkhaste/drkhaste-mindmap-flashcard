#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv, os, re, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")
SLUG = "gallbladder-disorders"

topics = []
for line in open(os.path.join(WORK, SLUG + ".topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith(("LESSON", "SOURCE", "COUNT")):
        continue
    if ". " in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

issues = []
print("=== %s: %d topics ===" % (SLUG, len(topics)))

# ---------- CSV ----------
csv_path = os.path.join(BASE, "flashcards-%s.csv" % SLUG)
raw = open(csv_path, encoding="utf-8").read()
if "\u0640" in raw:
    issues.append("CSV contains tatweel (U+0640)")
for ch in ["\u064b", "\u064c", "\u064d", "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"]:
    if ch in raw:
        issues.append("CSV contains harakat %r" % ch)
if re.search(r"<[A-Za-z][^>]*>", raw):
    issues.append("CSV contains HTML-like tags")
if "\u200b" in raw:
    issues.append("CSV contains zero-width space")

rows = list(csv.reader(raw.splitlines()))
if rows[0] != ["topic", "question", "answer", "starred"]:
    issues.append("header wrong: %r" % (rows[0],))
body = rows[1:]
for i, r in enumerate(body, 2):
    if len(r) != 4:
        issues.append("row %d has %d fields" % (i, len(r)))
        continue
    if r[3] not in ("0", "1"):
        issues.append("row %d bad starred %r" % (i, r[3]))
    if len(r[1]) < 8 or len(r[2]) < 20:
        issues.append("row %d too short" % i)
    if "  " in r[1] or "  " in r[2]:
        pass

counts = {t: 0 for t in topics}
for r in body:
    if len(r) == 4:
        if r[0] in counts:
            counts[r[0]] += 1
        else:
            issues.append("unknown topic: %r" % r[0][:80])

seen = {}
for i, r in enumerate(body, 2):
    if len(r) == 4:
        q = re.sub(r"\s+", " ", r[1]).lower()
        if q in seen:
            issues.append("duplicate question rows %d and %d: %s" % (seen[q], i, q[:80]))
        seen[q] = i

print("CSV rows:", len(body))
print("per-topic:", ", ".join("%d:%d" % (i, c) for i, c in enumerate(counts.values(), 1)))
print("min/max per topic:", min(counts.values()), max(counts.values()))
print("starred:", sum(1 for r in body if len(r) == 4 and r[3] == "1"))
print("physical lines:", len(raw.splitlines()), "(should equal", len(body) + 1, ")")
if len(raw.splitlines()) != len(body) + 1:
    issues.append("embedded newlines or blank physical lines")
for t in topics:
    if counts[t] < 6:
        issues.append("topic has <6 cards: %s" % t[:70])

# ---------- Mindmap ----------
mm_path = os.path.join(BASE, "mindmap-%s.md" % SLUG)
text = open(mm_path, encoding="utf-8").read()
if "\u0640" in text:
    issues.append("MINDMAP contains tatweel (U+0640)")
for ch in ["\u064b", "\u064c", "\u064d", "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"]:
    if ch in text:
        issues.append("MINDMAP contains harakat %r" % ch)
if re.search(r"<[A-Za-z][^>]*>", text):
    issues.append("MINDMAP contains HTML-like tags")
if "http://" in text or "https://" in text:
    issues.append("MINDMAP contains a URL")
if "![" in text:
    issues.append("MINDMAP contains image syntax")
if "{md}" in text:
    issues.append("MINDMAP contains internal {md} marker")

marker_re = re.compile(r"^###\s*مبحث:\s*(.*)$", re.M)
markers = [(m.start(), m.group(1).strip()) for m in marker_re.finditer(text)]
if len(markers) != len(topics):
    issues.append("MINDMAP has %d topic markers, expected %d" % (len(markers), len(topics)))
for i, (pos, title) in enumerate(markers):
    if i < len(topics) and title != topics[i]:
        issues.append("topic %d mismatch: %r != %r" % (i + 1, title[:70], topics[i][:70]))

bounds = [p for p, _ in markers] + [len(text)]
maps_total = 0
for idx in range(len(markers)):
    seg = text[bounds[idx]:bounds[idx + 1]]
    maps = re.findall(r"^--- نقشه:.*\|\s*(both|single)\s*$", seg, re.M)
    maps_total += len(maps)
    if not maps:
        issues.append("topic %d has no map" % (idx + 1))
    roots = re.findall(r"^#\s+(.+)$", seg, re.M)
    if len(roots) != len(maps):
        issues.append("topic %d: %d roots for %d maps" % (idx + 1, len(roots), len(maps)))
    levels = [(m.start(), len(m.group(1))) for m in re.finditer(r"^(#{1,6})\s+", seg, re.M)]
    for j in range(1, len(levels)):
        if levels[j][1] > levels[j - 1][1] + 1:
            issues.append("topic %d: level jump %d->%d near %r" % (idx + 1, levels[j - 1][1], levels[j][1], seg[levels[j][0]:levels[j][0] + 60]))
    # node title length (<=6 words) guidance
print("Mindmap maps:", maps_total, "| chars:", len(text))
print("topic markers:", len(markers))
for i, (p, t) in enumerate(markers, 1):
    seg = text[bounds[i - 1]:bounds[i]]
    print("  topic %2d: maps=%d roots=%d chars=%d" % (i, len(re.findall(r"^--- نقشه:.*\|\s*(both|single)\s*$", seg, re.M)), len(re.findall(r"^#\s+(.+)$", seg, re.M)), len(seg)))

if issues:
    print("\nISSUES:")
    for x in issues:
        print(" -", x)
    sys.exit(1)
print("\nOK: no structural issues detected.")