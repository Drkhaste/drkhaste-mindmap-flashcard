# -*- coding: utf-8 -*-
import re

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()

def level(h): return len(h) - len(h.lstrip("#"))

# 1) restore the topic marker for Barrett before its first map
needle = "--- نقشه: تعریف، عوامل خطر و غربالگری | both"
idx = next(i for i, l in enumerate(lines) if l == needle)
if not any(l.startswith("### مبحث: مری بارت") for l in lines[max(0, idx - 6):idx]):
    lines.insert(idx, "### مبحث: مری بارت (Barrett’s Esophagus)")
    lines.insert(idx + 1, "")

text = "\n".join(lines) + "\n"

# 2) subheadings for the two remaining single-child branches
text = text.replace(
    "## {red} علائم هشدار\n",
    "## {red} علائم هشدار\n\n### علائم هشدار\n\n### اقدام درست\n", 1)
text = text.replace(
    "## مری پرانقباض (Hypercontractile Esophagus یا Jackhammer Esophagus)",
    "## مری پرانقباض (Jackhammer)", 1)

# 3) drop one child heading from branches that still have too many
def drop_last_child(branch_start_text):
    global text
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l == branch_start_text)
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## ") or lines[j].startswith("# "):
            end = j
            break
    kids = [j for j in range(start + 1, end) if lines[j].startswith("### ")]
    if kids:
        del lines[kids[-1]]
        text = "\n".join(lines) + "\n"
        return True
    return False

print("achalasia drop:", drop_last_child("## درمان آشالازی"))
print("scleroderma drop:", drop_last_child("## اسکلرودرمی (Systemic Sclerosis)"))

open(p, "w", encoding="utf-8").write(text)
print("done")
