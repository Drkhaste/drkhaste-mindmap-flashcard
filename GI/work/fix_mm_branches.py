# -*- coding: utf-8 -*-
import re

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()

def level(h): return len(h) - len(h.lstrip("#"))
maps = [i for i, l in enumerate(lines, 1) if l.startswith("--- نقشه:")] + [len(lines) + 1]

branches = []
for mi in range(len(maps) - 1):
    start, end = maps[mi], maps[mi + 1] - 1
    block = lines[start - 1:end]
    heads = [(j, h) for j, h in enumerate(block, start) if re.match(r"^#{1,6}\s", h)]
    brs = [(j, h) for j, h in heads if level(h) == 2]
    for b_i, (pos, br) in enumerate(brs):
        endb = brs[b_i + 1][0] if b_i + 1 < len(brs) else start + len(block)
        children = [j for j, h in heads if pos < j < endb and level(h) == 3]
        branches.append((mi + 1, pos, br, children))

ins = {
    114: ["### هشدارهای بالینی", "### اقدام درست"],
    394: ["### نسبت با پایش pH"],
    439: ["### تعریف", "### نکته‌ی تشخیصی"],
    474: ["### داروهای مؤثر"],
    628: ["### تعریف"],
    696: ["### تعریف طول", "### اهمیت برای پیگیری"],
    730: ["### عوامل خطر", "### پیوند با پیشرفت"],
    740: ["### معنی هر وضعیت"],
    779: ["### پیگیری آندوسکوپیک", "### جایگاه جراحی"],
    852: ["### ویژگی‌ها"],
    993: ["### گزینه‌ها به مرحله بیماری", "### درمان تسکینی"],
    1041: ["### تعریف"],
    1087: ["### تعریف هر نوع"],
    1210: ["### ویژگی کلیدی", "### درمان"],
    1218: ["### ویژگی کلیدی", "### تفاوت با آشالازی"],
    1224: ["### مفهوم", "### علل و تأیید"],
    1231: ["### مکانیسم", "### نکته‌ی بالینی"],
    1387: ["### شرایط مستعدکننده", "### عوامل بیماری‌زا"],
    1454: ["### تظاهر", "### درمان"],
    1469: ["### تعریف", "### مکانیسم"],
    1491: ["### آسیب یاتروژنیک", "### پارگی خودبه‌خودی"],
    1555: ["### تشخیص", "### درمان"],
    1649: ["### مفهوم", "### مدیریت"],
    1830: ["### تعریف", "### ایجاد واریس"],
    1842: ["### بی‌علامت تا قبل از خونریزی", "### نشانه‌های پارگی"],
    1855: ["### روش اصلی", "### نقش در ارزیابی"],
}

deletes = set()
for mi, pos, br, children in branches:
    if len(children) > 5:
        deletes.add(children[-1])
        print("delete child heading line", children[-1], "in map", mi, br[:50])

ops = []
for ln, subs in ins.items():
    ops.append((ln, 0, subs))
for ln in deletes:
    ops.append((ln, 1, None))

ops.sort(key=lambda x: -x[0])
for ln, kind, payload in ops:
    if kind == 0:
        lines[ln] = lines[ln] + "\n\n" + "\n\n".join([str(s) for s in payload])
    else:
        assert lines[ln - 1].startswith("###"), lines[ln - 1][:60]
        del lines[ln - 1]

text = "\n".join(lines) + "\n"
text = text.replace("مسدودکننده‌های G2", "مسدودکننده‌های H2")
open(p, "w", encoding="utf-8").write(text)
print("applied", len(ops), "ops")
