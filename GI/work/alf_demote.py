import csv

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-liver-failure.csv"
rows = list(csv.reader(open(p, encoding="utf-8", newline="")))
header, body = rows[0], rows[1:]

# 1-based file line numbers to demote from starred (keep ~25 of 134)
demote = {8, 26, 37, 39, 41, 44, 49, 63, 64, 78, 79, 82, 86, 98, 99, 109, 113, 117}

for ln in demote:
    i = ln - 2
    assert 0 <= i < len(body), ln
    assert body[i][3] == "1", (ln, body[i][3])
    body[i][3] = "0"

with open(p, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(header)
    w.writerows(body)

print("starred now", sum(1 for r in body if r[3] == "1"), "of", len(body))