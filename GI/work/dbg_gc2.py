# -*- coding: utf-8 -*-
import os, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")
raw = open(p, encoding="utf-8").read()

print("first 3 lines:")
print("\n".join(raw.splitlines()[:3])[:800])
print("\n---- codepoints around U+064B ----")
idx = raw.find("\u064b")
print("idx", idx)
print(repr(raw[idx-200:idx+200]))
print("---- char codes of ZWNJ occurrences ----")
print(collections.Counter(hex(ord(c)) for c in raw if ord(c) > 0x2000 and ord(c) < 0x0700).most_common(10))
