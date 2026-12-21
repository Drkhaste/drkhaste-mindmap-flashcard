import re, sys
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-peptic-ulcer.md"
lines = open(p, encoding="utf-8").read().split("\n")
print("lines:", len(lines))

bad = [i + 1 for i, l in enumerate(lines) if "+-" in l]
print("artifact '+-' lines:", bad[:5])

topics = [(i + 1, l) for i, l in enumerate(lines) if l.startswith("### مبحث:")]
print("topic markers:", len(topics))
expected = [
 "تعریف، فیزیولوژی و مکانیسم دفاع مخاط معده",
 "اپیدمیولوژی، عوامل خطر و پاتوفیزیولوژی زخم پپتیک",
 "عفونت هلیکوباکتر پیلوری",
 "علل زخم پپتیک و بیماری‌های مرتبط",
 "تظاهرات بالینی و عوارض زخم پپتیک",
 "روش‌های تشخیص و تشخیص افتراقی",
 "درمان دارویی و ریشه‌کنی هلیکوباکتر پیلوری",
 "درمان زخم ناشی از NSAID و مدیریت اختصاصی زخم معده و دوازدهه",
 "زخم‌های مقاوم به درمان و دیسپپسی",
 "جراحی زخم پپتیک و روش‌های جراحی",
 "عوارض جراحی معده و واگوتومی",
 "عوارض دارویی، پیشگیری و پیگیری طولانی‌مدت",
]
ok = True
if len(topics) != 12:
    ok = False
    print("TOPIC COUNT BAD")
for n, (ln, t) in enumerate(topics, 1):
    exp = "### مبحث: " + expected[n - 1]
    flag = "OK" if t == exp else "MISMATCH"
    if flag != "OK":
        ok = False
    print(n, flag, "|", t[:90])

# maps
mapidx = [i for i, l in enumerate(lines) if l.startswith("--- نقشه:")]
print("maps:", len(mapidx))
h1 = [i for i, l in enumerate(lines) if re.match(r"^# ", l)]
print("h1 roots:", len(h1))

# structure per map
problems = []
for mi, start in enumerate(mapidx):
    end = mapidx[mi + 1] if mi + 1 < len(mapidx) else len(lines)
    seg = lines[start:end]
    # find headings
    heads = []
    for i, l in enumerate(seg, start=start):
        m = re.match(r"^(#{1,6}) (.+)$", l)
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))
    # map separator must be first non-empty-ish; root must be # 
    if not heads or heads[0][1] != 1:
        problems.append((mi + 1, "no root #"))
        continue
    # level jumps
    for a, b in zip(heads, heads[1:]):
        if b[1] - a[1] > 1:
            problems.append((mi + 1, f"jump {a[1]}->{b[1]} at line {b[0]}"))
    # branches (##) and their ### children
    branches = [h for h in heads if h[1] == 2]
    for j, br in enumerate(branches):
        b_end = branches[j + 1][0] if j + 1 < len(branches) else len(seg)
        kids = [h for h in heads if br[0] < h[0] < b_end and h[1] == 3]
        if not (2 <= len(kids) <= 5):
            problems.append((mi + 1, f"branch '{br[2][:30]}' has {len(kids)} children"))
    if not (3 <= len(branches) <= 7):
        problems.append((mi + 1, f"{len(branches)} branches"))

# forbidden content
for i, l in enumerate(lines, 1):
    if re.search(r"<[a-zA-Z/]", l):
        problems.append((i, "html-ish", l[:60]))
    if "http" in l.lower() or "![" in l:
        problems.append((i, "url/image", l[:60]))

print("problems:", len(problems))
for x in problems[:40]:
    print(x)

print("OK" if not problems and ok else "FIX NEEDED")