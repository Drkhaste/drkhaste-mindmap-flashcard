# -*- coding: utf-8 -*-
import os, re, unicodedata

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")
OUT = os.path.join(BASE, "mindmap-acute-viral-hepatitis.md")

def norm(s):
    s = s.replace("возможен", "ممکن")
    s = re.sub(r"Glecaprev[ير]", "Glecaprevir", s)
    s = s.replace("شیرینی", "شیردهی")
    s = s.replace("\u0640", "")
    s = s.replace("\u064a", "\u06cc").replace("\u0649", "\u06cc")
    s = s.replace("\u0643", "\u06a9").replace("\u0629", "\u0647")
    out = []
    for ch in s:
        if unicodedata.category(ch) == "Mn":
            continue
        out.append(ch)
    return "".join(out)

parts = []
for name in ["mm_vh_p1.md", "mm_vh_p2.md", "mm_vh_p3.md", "mm_vh_p4.md"]:
    with open(os.path.join(WORK, name), encoding="utf-8") as f:
        parts.append(f.read().strip())

text = "\n\n".join(parts) + "\n"
text = norm(text)

COLOR_MAP = {
    "نشانه‌های بیماری شدید": "red",
    "هپاتیت برق‌آسا": "red",
    "درمان": "purple",
    "درمان و واکسن": "purple",
    "درمان و پیشگیری": "purple",
    "پیشگیری و پیگیری": "green",
    "پیشگیری از انتقال": "green",
    "مقایسه نهایی": "orange",
    "پایش و درمان علامتی": "yellow",
}
out_lines = []
for l in text.splitlines():
    m = re.match(r"^## (.+)$", l)
    if m and m.group(1) in COLOR_MAP:
        l = "## {" + COLOR_MAP[m.group(1)] + "} " + m.group(1)
    out_lines.append(l)
text = "\n".join(out_lines) + ("\n" if text.endswith("\n") else "")
with open(OUT, "w", encoding="utf-8") as f:
    f.write(text)
print("written", OUT, len(text), "chars")