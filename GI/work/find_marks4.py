import csv
rows = list(csv.reader(open('/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-gallbladder-disorders.csv', encoding='utf-8')))
bad = set('ًٌٍ\u0640')
for i, r in enumerate(rows[1:], 2):
    for fi, field in enumerate(r[:2]):
        for j, ch in enumerate(field):
            if ch in bad:
                print('row', i, 'field', fi, 'idx', j, repr(field[j-6:j+6]), [hex(ord(c)) for c in field[j-3:j+3]])