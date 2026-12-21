# -*- coding: utf-8 -*-
import csv, collections, re, sys

PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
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

with open(PATH, encoding="utf-8", newline="") as f:
    raw = f.read()
rows = list(csv.reader(raw.splitlines()))

print("header:", rows[0])
assert rows[0] == ["topic", "question", "answer", "starred"], "header bad"
body = rows[1:]
print("data rows:", len(body))
assert all(len(r) == 4 for r in body), [i for i, r in enumerate(body, 2) if len(r) != 4]

topics = collections.Counter(r[0] for r in body)
print("topics:", len(topics))
for t in TOPICS:
    print(f"  {topics[t]:3d}  {t}")
print("unknown topics:", [t for t in topics if t not in TOPICS])
assert set(topics) == set(TOPICS)

dupes = [q for q, c in collections.Counter(r[1] for r in body).items() if c > 1]
print("duplicate questions:", len(dupes))
assert not dupes

bad_chars = []
for i, r in enumerate(body, 2):
    for field in r:
        if "\u0640" in field:
            bad_chars.append((i, "tatweel"))
        if re.search(r"[\u064b-\u065f\u0670]", field):
            bad_chars.append((i, "harakat"))
        if "<" in field or ">" in field:
            bad_chars.append((i, "html-ish"))
        if re.search(r"[\u064a\u0649\u0649]", field) or "\u064a" in field:
            pass
print("bad chars:", bad_chars[:10], "count", len(bad_chars))
assert not bad_chars

# arabic yeh/kaf detection
arab = []
for i, r in enumerate(body, 2):
    for j, field in enumerate(r):
        if "\u064a" in field or "\u0649" in field or "\u0643" in field or "\u0629" in field or "\u0628" in field or "\u0647" in field or "\u0639" in field:
            arab.append((i, j))
print("arabic letter hits:", len(arab), arab[:10])

stars = collections.Counter(r[3] for r in body)
print("starred values:", stars)
print("starred pct:", round(100 * stars.get("1", 0) / len(body), 1))

short = []
for i, r in enumerate(body, 2):
    if len(r[2].strip()) < 20:
        short.append((i, r[2]))
print("very short answers:", short)

print("OK")