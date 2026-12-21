import csv, unicodedata
rows = list(csv.reader(open('/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-gallbladder-disorders.csv', encoding='utf-8')))
bad = set('ًٌٍ\u0640')
for i, r in enumerate(rows[1:], 2):
    for fi, field in enumerate(r[:2]):
        for j, ch in enumerate(field):
            if ch in bad:
                seg = field[j-8:j+8]
                print('row', i, 'field', fi, 'idx', j, repr(seg))
                print('   ', [(c, hex(ord(c)), unicodedata.name(c, '?')) for c in seg])