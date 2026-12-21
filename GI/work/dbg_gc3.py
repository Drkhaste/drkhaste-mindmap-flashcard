# -*- coding: utf-8 -*-
import os, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")
raw = open(p, encoding="utf-8").read()

print("ends with 0:", raw.count(",0\n"), " ends with 1:", raw.count(",1\n"))
print("lines:", len(raw.splitlines()))

chars = collections.Counter(ord(c) for c in raw)
interesting = {k: v for k, v in chars.items() if k in (0x0640, 0x064B, 0x200C, 0x064C, 0x0651, 0x0652, 0x0650)}
print("interesting codepoints:", {hex(k): v for k, v in interesting.items()})

idx = raw.find("\u064b")
print("idx", idx)
print("codes there:", [hex(ord(c)) for c in raw[idx:idx+5]])
