import csv, collections, sys
p = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv'
rows = list(csv.reader(open(p, encoding='utf-8')))
print('rows', len(rows) - 1, 'header', rows[0])
c = collections.Counter(r[0] for r in rows[1:])
for k, v in c.items():
    print(v, '|', k)
print('starred', sum(1 for r in rows[1:] if r[3] == '1'))