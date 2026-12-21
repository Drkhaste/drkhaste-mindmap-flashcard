# -*- coding: utf-8 -*-
import re, collections
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
text = open(p, encoding="utf-8").read()
lines = text.splitlines()
print("chars:", len(text), "lines:", len(lines))
print("G2 occurrences:", text.count("G2"))
print("H2 occurrences:", text.count("H2"))
print("max heading level:", max(len(l) - len(l.lstrip('#')) for l in lines if re.match(r"^#{1,6}\s", l)))
print("levels:", collections.Counter(len(l) - len(l.lstrip('#')) for l in lines if re.match(r"^#{1,6}\s", l)))
print("first 3 lines:", lines[:3])
print("last 3 lines:", lines[-3:])
print("marker count:", len(re.findall(r"^### مبحث:", text, flags=re.M)))
print("map count:", len(re.findall(r"^--- نقشه:", text, flags=re.M)))
print("links/images:", len(re.findall(r"\[[^\]]*\]\(|!\[", text)))
print("http:", len(re.findall(r"https?://", text)))
print("html tags:", len(re.findall(r"<[a-zA-Z/][^>]{0,30}>", text)))
