#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import importlib.util, os, sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PARTS = os.path.join(BASE, "work")
OUT = os.path.join(BASE, "mindmap-gallbladder-disorders.md")

topics = []
for line in open(os.path.join(PARTS, "gallbladder-disorders.topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith(("LESSON", "SOURCE", "COUNT")):
        continue
    if ". " in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

maps_by_topic = {i: [] for i in range(1, 13)}
for fname in ["mm_gb_a.py", "mm_gb_b.py", "mm_gb_c.py", "mm_gb_d.py"]:
    path = os.path.join(PARTS, fname)
    spec = importlib.util.spec_from_file_location(fname[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for m in mod.MAPS:
        maps_by_topic[m["t"]].append(m)

def clean(s):
    for ch in ("\u0640",):
        s = s.replace(ch, "-")
    for ch in ("\u064b", "\u064c", "\u064d", "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"):
        s = s.replace(ch, "")
    return s


lines = []
for i, topic in enumerate(topics, 1):
    lines.append("### مبحث: " + clean(topic))
    lines.append("")
    if not maps_by_topic[i]:
        print("NO MAP for topic", i, topic[:60])
        continue
    for m in maps_by_topic[i]:
        lines.append("--- نقشه: " + clean(m["title"]) + " | both")
        lines.append("# " + clean(m["root"]))
        lines.append("")
        for level, heading, body in m["nodes"]:
            lines.append("#" * level + " " + clean(heading))
            if body:
                lines.append("")
                lines.append(clean(body))
            lines.append("")

text = "\n".join(lines).rstrip("\n") + "\n"
with open(OUT, "w", encoding="utf-8") as f:
    f.write(text)

print("topics:", len(topics))
print("maps:", sum(len(v) for v in maps_by_topic.values()))
print("chars:", len(text))