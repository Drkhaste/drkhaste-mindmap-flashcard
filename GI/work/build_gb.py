#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv, os, importlib.util

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PARTS = os.path.join(BASE, "work", "parts")
OUT = os.path.join(BASE, "flashcards-gallbladder-disorders.csv")

topics = []
for line in open(os.path.join(BASE, "work", "gallbladder-disorders.topics.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith(("LESSON", "SOURCE", "COUNT")):
        continue
    if ". " in line[:5]:
        topics.append(line.split(". ", 1)[1].strip())

def clean(s):
    for ch in ("\u0640",):
        s = s.replace(ch, "-")
    for ch in ("\u064b", "\u064c", "\u064d", "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"):
        s = s.replace(ch, "")
    return s


rows = []
STARR_KEYS = [
 "کلدوک چه مسیری رو می‌ره",
 "شریان سیستیک و مثلث",
 "سه نوع اصلی سنگ",
 "پاتوژنز سنگ کلسترولی",
 "سنگ‌های پیگمانته سیاه",
 "چه مواردی کولسیستکتومی پیشگیرانه",
 "«قولنج» معمولاً موجی",
 "سونوگرافی در بیماری صفراوی",
 "درمان قطعی قولنج",
 "آیا داروهای حل‌کننده سنگ جایگزین",
 "کولسیستیت حاد چطور تعریف می‌شه",
 "تظاهر بالینی کولسیستیت حاد",
 "معیارهای تشخیص کولسیستیت حاد",
 "آیا آنتی‌بیوتیک جای جراحی",
 "کولسیستیت آمفیزماتوز",
 "سندرم میریزی",
 "کولسیستیت حاد بدون سنگ چطور تعریف می‌شه",
 "درمان کولسیستیت بدون سنگ",
 "پولیپ کیسه صفرا چیست",
 "پولیپ‌های ۱۰ میلی‌متر",
 "دیسکینزی یا اختلال عملکردی",
 "کلانژیت حاد چطور تعریف می‌شه",
 "تریاد شارکو",
 "تشخیص کلانژیت حاد با سه گروه",
 "ERCP در پانکراتیت صفراوی",
 "کلانژیوکارسینوما چطور تعریف می‌شه",
 "نشانگر CA19-9",
 "کلانژیت اسکلروزان اولیه یا PSC",
 "تشخیص PSC",
 "کلانژیت مرتبط با IgG4",
 "تنگی صفراوی چطور تعریف می‌شه",
 "آسیب مجاری صفراوی پس از جراحی",
 "الگوریتم برخورد به بیمار با درد RUQ",
]

def is_starred(q):
    return 1 if any(clean(k) in clean(q) for k in STARR_KEYS) else 0

for i in range(1, 13):
    path = os.path.join(PARTS, "gb_t%02d.py" % i)
    spec = importlib.util.spec_from_file_location("gb_t%02d" % i, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if mod.T != topics[i - 1]:
        print("MISMATCH topic", i, repr(mod.T), "!=", repr(topics[i - 1]))
    for q, a, s in mod.ROWS:
        rows.append((clean(mod.T), clean(q), clean(a), str(is_starred(q))))

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerow(["topic", "question", "answer", "starred"])
    for r in rows:
        w.writerow(r)

print("topics:", len(topics))
print("rows:", len(rows))
print("starred:", sum(1 for r in rows if r[3] == "1"))
print("percent starred: %.1f" % (100.0 * sum(1 for r in rows if r[3] == "1") / len(rows)))