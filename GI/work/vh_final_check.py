# -*- coding: utf-8 -*-
import csv, re, collections, sys

CSV_PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
MM_PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-acute-viral-hepatitis.md"
TOPICS = [
    "کلیات، ساختار و پاتوژنز هپاتیت‌های ویروسی",
    "تظاهرات بالینی و ارزیابی اولیه هپاتیت حاد",
    "هپاتیت A یا HAV",
    "هپاتیت B یا HBV",
    "هپاتیت D یا HDV",
    "هپاتیت C یا HCV",
    "هپاتیت E یا HEV",
    "نارسایی حاد کبد یا Acute Liver Failure",
    "مدیریت کلی هپاتیت حاد ویروسی",
    "پیشگیری و مقایسه نهایی هپاتیت‌های ویروسی",
]

rows = list(csv.reader(open(CSV_PATH, encoding="utf-8", newline="")))[1:]
assert len(rows) == 146, len(rows)
assert all(len(r) == 4 for r in rows)
assert collections.Counter(r[0] for r in rows) == collections.Counter({t: sum(1 for r in rows if r[0] == t) for t in TOPICS})
assert not [q for q, c in collections.Counter(r[1] for r in rows).items() if c > 1]
assert sum(1 for r in rows if r[3] == "1") == 31

def bad(field):
    return (("\u0640" in field) or bool(re.search(r"[\u064b-\u065f\u0670]", field))
            or re.search(r"[\u0400-\u04ff]", field) or "\u064a" in field or "\u0649" in field
            or "\u0643" in field or "\u0629" in field or "<" in field or ">" in field
            or "مؤدنه" in field or "\\u200c" in field)

issues = [(i, j, f[:60]) for i, r in enumerate(rows, 2) for j, f in enumerate(r) if bad(f)]
print("CSV issues:", len(issues), issues[:5])
print("CSV rows:", len(rows), "starred:", sum(1 for r in rows if r[3] == "1"))
print("per topic:", [sum(1 for r in rows if r[0] == t) for t in TOPICS])
print("sentences >3:", [(i, len(re.findall(r"[.!?]+(?:[\s\"]|$)", r[2]))) for i, r in enumerate(rows, 2) if len(re.findall(r"[.!?]+(?:[\s\"]|$)", r[2])) > 3])

lines = open(MM_PATH, encoding="utf-8").read().splitlines()
print("MM first:", lines[0][:50])
print("MM topic markers:", sum(1 for l in lines if l.startswith("### مبحث:")))
print("MM maps:", sum(1 for l in lines if l.startswith("--- نقشه:")))
print("MM h1:", sum(1 for l in lines if re.match(r"^# ", l) and not l.startswith("## ")))
print("MM h2/h3:", sum(1 for l in lines if l.startswith("## ")), sum(1 for l in lines if l.startswith("### ")))
print("MM html/url:", [l[:60] for l in lines if "http" in l or "![" in l or "](" in l or "<" in l or ">" in l][:5])
print("MM long titles (non-topic):",
      [(i, len(re.sub(r"^\{[^}]*\}\s*", "", m.group(2)).split()))
       for i, l in enumerate(lines, 1)
       for m in [re.match(r"^(#{1,6})\s+(.*)$", l)] if m and not l.startswith("### مبحث:") and len(re.sub(r"^\{[^}]*\}\s*", "", m.group(2)).split()) > 6])