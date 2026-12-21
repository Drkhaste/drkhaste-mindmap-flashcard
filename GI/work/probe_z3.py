# -*- coding: utf-8 -*-
import csv
Z = chr(0x200C)
PATH = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-viral-hepatitis.csv"
rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))[1:]
needles = {
    "معمولا": "معمول" + Z + "ا",
    "بهتنهایی": "به" + Z + "تنهایی",
    "می‌شه": "می" + Z + "شه",
}
for label, nd in needles.items():
    bad = sum(1 for r in rows for f in r if nd not in f and ("معمولا" if label == "معمولا" else "بهتنهایی" if label == "بهتنهایی" else "می ") in f)
    print(label, "bad occurrences:", bad)
print("sample:", repr(rows[1][2][:80]))