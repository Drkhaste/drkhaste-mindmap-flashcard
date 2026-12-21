import csv
rows = list(csv.reader(open('/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-gallbladder-disorders.csv', encoding='utf-8')))
bad = set('ًٌٍ\u0640')
for i, r in enumerate(rows[1:], 2):
    for field in r[:2]:
        for j, ch in enumerate(field):
            if ch in bad:
                print(i, hex(ord(ch)), j, repr(field[j-12:j+12]))