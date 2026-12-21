# -*- coding: utf-8 -*-
import csv, os, sys, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vh_rows_a as a
import vh_rows_b as b
import vh_rows_c as c

def clean(s):
    s = s.replace("\\\\u200c", chr(0x200C))
    s = s.replace("\\u200c", chr(0x200C))
    s = s.replace("\u0640", "")
    s = s.replace("\u064a", "\u06cc").replace("\u0649", "\u06cc")
    s = s.replace("\u0643", "\u06a9")
    s = s.replace("\u0629", "\u0647")
    out = []
    for ch in s:
        if unicodedata.category(ch) == "Mn":
            continue
        out.append(ch)
    return "".join(out)

OUT = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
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

rows = []
SKIP_PREFIX = (
    "تفاوت ایمنی ناشی از عفونت قبلی و واکسن در HBV",
    "واکسن HBV در بارداری چه وضعیتی",
)
KEEP_STARRED = (
    "هپاتیت حاد ویروسی یعنی چی",
    "کدام ویروس‌ها مزمن",
    "HDV چطور روند پیشرفت",
    "نشانه‌های بیماری شدید",
    "چرا در بیمار با اختلال هوشیاری",
    "چرا استامینوفن در شرح حال",
    "در دیفرنسیال آسیب حاد کبد",
    "تشخیص اصلی هپاتیت A حاد",
    "عوارض مهم HAV",
    "مارکرهای مهم سرولوژیک HBV",
    "احتمال مزمن شدن HBV",
    "درمان هپاتیت B حاد",
    "برنامه پیشگیری از انتقال مادر به نوزاد HBV",
    "Coinfection و Superinfection در HDV",
    "تشخیص HDV با چه آزمایش‌هایی",
    "درمان HDV چیه",
    "Anti-HCV و HCV RNA",
    "الگوریتم تشخیص HCV",
    "درمان HCV حاد",
    "پیشگیری از HCV چطوره",
    "HEV در بارداری چه وضعیتی",
    "هپاتیت E در بارداری چه عوارضی",
    "Ribavirin در بارداری",
    "نارسایی حاد کبد یا ALF چطور تعریف",
    "معیارهای King's College",
    "در بیمار با هپاتیت حاد و INR بالا",
    "پایش بیمار با هپاتیت حاد",
    "پیگیری بعد از بهبود HBV و HCV",
    "علائم هشدار در مدیریت",
    "پیشگیری از HBV چه ابزارهایی",
    "از جدول مقایسه نهایی، مارکر اصلی",
)
for mod in (a, b, c):
    for name in dir(mod):
        if name.startswith("ROWS_"):
            for r in getattr(mod, name):
                if r[1].startswith(SKIP_PREFIX):
                    continue
                star = 1 if any(r[1].startswith(p) for p in KEEP_STARRED) else 0
                rows.append((r[0], r[1], r[2], star))

# sanity: topics must match
seen = {}
for t, q, ans, star in rows:
    seen.setdefault(t, 0)
    seen[t] += 1

bad = [t for t in seen if t not in TOPICS]
print("topics used:", len(seen))
print("bad topics:", bad)
for t in TOPICS:
    print(t, "->", seen.get(t, 0))
print("TOTAL", len(rows))

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerow(["topic", "question", "answer", "starred"])
    for t, q, ans, star in rows:
        w.writerow([clean(t), clean(q), clean(ans), star])
print("written", OUT, os.path.getsize(OUT))