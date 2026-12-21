# -*- coding: utf-8 -*-
import os, csv, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")
raw = open(p, encoding="utf-8").read()

print("---- context 250-420 ----")
print(repr(raw[250:420]))
print("---- last 200 ----")
print(repr(raw[-400:]))

rows = list(csv.reader(raw.splitlines()))
print("---- sample rows ----")
for r in rows[1:4]:
    print(len(r), repr(r[0][:40]), "|", repr(r[1][:40]), "|", repr(r[3]))
print("---- star per topic ----")
c = collections.Counter((r[0][:20], r[3]) for r in rows[1:])
print(c.most_common(10))
