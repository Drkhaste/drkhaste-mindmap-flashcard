import csv

p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-acute-liver-failure.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8")))
print("total", len(rows), "starred", sum(1 for r in rows if r["starred"] == "1"))
for i, r in enumerate(rows, start=2):
    if r["starred"] == "1":
        print(i, "|", r["topic"][:40], "|", r["question"][:100])