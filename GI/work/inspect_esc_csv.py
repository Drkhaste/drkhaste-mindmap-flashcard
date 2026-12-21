import csv, sys, collections
p='/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv'
with open(p, encoding='utf-8', newline='') as f:
    rd=csv.reader(f)
    rows=list(rd)
print('header:', rows[0])
print('total lines incl header:', len(rows))
print('all 4 cols:', all(len(r)==4 for r in rows))
c=collections.Counter(r[0] for r in rows[1:])
for k,v in c.items(): print(v, repr(k))
print('first 2:')
for r in rows[1:3]: print(r)
