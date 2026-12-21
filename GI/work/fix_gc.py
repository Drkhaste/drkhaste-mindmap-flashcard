# -*- coding: utf-8 -*-
import csv, os, re, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv")

GOLDEN = [
 "مراحل یک سرطان رو با سرطان دیگه",
 "شیمی‌رادیوتراپی قطعی یعنی چه",
 "R0، R1 و R2",
 "عوامل خطر کارسینوم سلول سنگفرشی",
 "مری بارت دقیقاً چیه",
 "خطر آدنوکارسینوم در مری بارت",
 "تفاوت T1a و T1b",
 "تومورهای T1a منتخب",
 "H. pylori چطور",
 "نوع منتشر سرطان معده",
 "E-cadherin و جهش CDH1",
 "درمان پری‌اپراتیو و ادجوانت",
 "سرطان معده متاستاتیک چه نشانگرها",
 "سندرم لینچ چطور تعریف",
 "MSI-H در سرطان کولورکتال چه نکته",
 "در مرحله‌بندی کولورکتال",
 "در سرطان کولون مرحله III",
 "سرطان کانال مقعد چه نوع بافت‌شناختی",
 "درمان غیرمتاستاتیک SCC کانال مقعد",
 "غربالگری HCC",
 "تشخیص تصویربرداری HCC",
 "مرحله‌بندی BCLC",
 "درمان سیستمیک خط اول HCC",
 "پاتوژنز و پاتولوژی سرطان پانکراس",
 "مرحله‌بندی سرطان پانکراس بر اساس قابلیت رزکسیون",
 "سرطان کیسه صفرا از نظر اپیدمیولوژی",
 "رابطه سنگ صفرا",
 "درمان جراحی سرطان کیسه صفرا",
 "کلانژیوکارسینوما چیه",
 "درمان کلانژیوکارسینوما در سه نوع",
 "GIST چه تعریفی",
 "پاتوژنز و ژنتیک GIST",
 "درمان GIST پیشرفته",
 "گرید کردن NET بر اساس Ki-67",
 "آدنوکارسینوم روده باریک نسبت به کولورکتال",
 "سرطان آمپول واتر چیه",
 "انواع تومورهای آپاندیس",
 "لنفوم MALT معده چه ارتباطی",
 "عوارض مهم شیمی‌درمانی",
 "عوارض ایمونوتراپی",
 "اصول مراقبت حمایتی",
 "مدیریت سوءتغذیه",
]

def clean(s):
    for ch in ("\u0640",):
        s = s.replace(ch, "")
    return "".join(ch for ch in s if not ("\u064b" <= ch <= "\u0652"))

rows = list(csv.reader(open(CSV_PATH, encoding="utf-8").read().splitlines()))
header, body = rows[0], rows[1:]
out = [header]
stars = 0
for t, q, a, s in body:
    t, q, a = clean(t), clean(q), clean(a)
    star = 1 if any(k in q for k in GOLDEN) else 0
    stars += star
    out.append([t, q, a, str(star)])

with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerows(out)

print("rows", len(out) - 1, "starred", stars, "pct", round(100 * stars / (len(out) - 1)))
