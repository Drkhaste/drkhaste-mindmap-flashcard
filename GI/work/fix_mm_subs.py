# -*- coding: utf-8 -*-
import re, sys

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
text = open(p, encoding="utf-8").read()

# branch heading -> subheadings to insert directly after it (before its intro)
fixes = {
    "## {red} هشدارها و نکات مهم": ["### هشدارهای بالینی", "### اقدام درست"],
    "## {red} علائم هشدار": ["### علائم هشدار", "### اقدام درست"],
    "## امپدانس مری (Esophageal Impedance)": ["### کاربردها", "### نسبت با پایش pH"],
    "## تعریف GERD": ["### تعریف", "### نکته‌ی تشخیصی"],
    "## عوامل خطر و تشدیدکننده‌ها": ["### عوامل کلیدی", "### نکته‌ی مواد غذایی"],
    "## تعریف و جایگاه بالینی": ["### تعریف", "### نکته‌ی ظاهری"],
    "## طول قطعه بارت": ["### تعریف طول", "### اهمیت برای پیگیری"],
    "## عوامل افزایش خطر پیشرفت": ["### عوامل خطر", "### پیوند با پیشرفت"],
    "## طبقه‌بندی پاتولوژیک": ["### معنی هر وضعیت", "### هشدار تأیید پاتولوژی"],
    "## پیگیری پس از درمان و جایگاه جراحی": ["### پیگیری آندوسکوپیک", "### جایگاه جراحی"],
    "## دیورتیکول میانی مری (Mid-Esophageal Diverticulum)": ["### ویژگی‌ها", "### ارزیابی در بیمار علامت‌دار"],
    "## سرطان مری: درمان": ["### گزینه‌ها به مرحله بیماری", "### درمان تسکینی"],
    "## تعریف و مکانیسم": ["### تعریف", "### عوامل و علت‌شناسی"],
    "## طبقه‌بندی شیکاگو آشالازی": ["### تعریف هر نوع", "### معنی هر نوع"],
    "## حرکات غیرموثر مری (Ineffective Esophageal Motility)": ["### ویژگی کلیدی", "### درمان"],
    "## فقدان انقباض‌پذیری مری (Absent Contractility)": ["### ویژگی کلیدی", "### تفاوت با آشالازی"],
    "## انسداد خروجی محل اتصال مری و معده (EGJ Outflow Obstruction)": ["### مفهوم", "### علل و تأیید"],
    "## اختلالات حرکتی وابسته به اپیوئیدها": ["### مکانیسم", "### نکته‌ی بالینی"],
    "## ازوفاژیت عفونی: زمینه‌ها و عوامل": ["### شرایط مستعدکننده", "### عوامل بیماری‌زا"],
    "## ازوفاژیت ناشی از پرتودرمانی": ["### تظاهر", "### درمان"],
    "## بورهاو: تعریف و مکانیسم": ["### تعریف", "### مکانیسم"],
    "## علل پرفوراسیون مری": ["### آسیب یاتروژنیک", "### پارگی خودبه‌خودی"],
    "## مالوری-وایس: تشخیص و درمان": ["### تشخیص", "### درمان"],
    "## دیسکشن داخل‌دیواره‌ای مری": ["### مفهوم", "### مدیریت"],
    "## تعریف و مکانیسم": ["### تعریف", "### ایجاد واریس"],
    "## تظاهرات بالینی": ["### بی‌علامت تا قبل از خونریزی", "### نشانه‌های پارگی"],
    "## تشخیص": ["### روش اصلی", "### نقش در ارزیابی"],
}

missing = []
for heading, subs in fixes.items():
    # only first occurrence per unique heading string; skip duplicates handled below
    if heading not in text:
        missing.append(heading)
        continue
    if heading == "## تعریف و مکانیسم":
        # two different maps share this heading: fix both occurrences
        parts = text.split(heading)
        if len(parts) < 3:
            missing.append(heading + " (occurrences)")
            continue
        text = heading.join([parts[0], heading + "\n\n### تعریف\n\n### ایجاد واریس", parts[2]])
        text = text.replace(heading + "\n\n### تعریف\n\n### عوامل و علت‌شناسی",
                            heading + "\n\n### تعریف\n\n### عوامل و علت‌شناسی", 1)
        continue
    if heading == "## تظاهرات بالینی":
        parts = text.split(heading)
        if len(parts) < 3:
            missing.append(heading + " (occurrences)")
            continue
        text = heading.join([parts[0], heading + "\n\n### بی‌علامت تا قبل از خونریزی\n\n### نشانه‌های پارگی", parts[2]])
        continue
    if heading == "## تشخیص":
        parts = text.split(heading)
        if len(parts) < 3:
            missing.append(heading + " (occurrences)")
            continue
        text = heading.join([parts[0], heading + "\n\n### روش اصلی\n\n### نقش در ارزیابی", parts[2]])
        continue
    if heading == "## تعریف و مکانیسم":
        pass
    block = heading + "\n\n" + "\n\n".join(subs) + "\n"
    text = text.replace(heading + "\n", block, 1)

if missing:
    print("NOT FOUND:")
    for m in missing:
        print(" -", m)

open(p, "w", encoding="utf-8").write(text)
print("done")
