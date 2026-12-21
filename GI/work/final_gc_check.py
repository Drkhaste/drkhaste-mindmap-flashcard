# -*- coding: utf-8 -*-
import csv, os, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")
raw = open(p, "rb").read()
print("BOM:", raw[:3] == b"\xef\xbb\xbf")
text = raw.decode("utf-8")
rows = list(csv.reader(text.splitlines()))
print("header:", rows[0], "data rows:", len(rows) - 1)
print("any embedded newline in fields:", any("\n" in c or "\r" in c for r in rows for c in r))
print("any leading/trailing space in fields:", any(c != c.strip() for r in rows for c in r))
print("max answer length:", max(len(r[2]) for r in rows[1:]))

c = collections.Counter(r[0] for r in rows[1:])
print("\nper topic:")
for t, n in c.items():
    print("  %2d  %s" % (n, t))
print("total:", sum(c.values()))

print("\nsample rows:")
for r in rows[1:4]:
    print("  -", r[0][:30], "||", r[1][:70])
print("  ...")
print("  -", rows[-1][0][:30], "||", rows[-1][1][:70])
