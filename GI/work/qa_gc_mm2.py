# -*- coding: utf-8 -*-
import os, re

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
p = os.path.join(BASE, "mindmap-gastrointestinal-cancers.md")
text = open(p, encoding="utf-8").read()
lines = text.splitlines()

print("chars:", len(text), "lines:", len(lines))
print("last 3 lines:")
for l in lines[-3:]:
    print("  ", repr(l[:120]))
print("starts with newline:", text.startswith("\n"))
print("ends with newline:", text.endswith("\n"))
print("stray --- lines:", [i + 1 for i, l in enumerate(lines) if l.startswith("---") and not l.startswith("--- نقشه:")])
print("directive tokens:", sorted(set(re.findall(r"\{(red|purple|yellow|orange|green|blue|teal|pink|dark|dotted)\}", text))))
print("topic markers:", len(re.findall(r"^### مبحث: ", text, re.M)))
print("maps:", len(re.findall(r"^--- نقشه: .* \| both$", text, re.M)))
print("has {md}:", "{md}" in text)
print("html tag:", bool(re.search(r"<[A-Za-z][^>]*>", text)))
print("image:", "![" in text)
print("url:", "http" in text.lower())
