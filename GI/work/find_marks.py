import csv, sys
rows = list(csv.reader(open('/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-gallbladder-disorders.csv', encoding='utf-8')))
bad = set('ًٌٍ')
for i, r in enumerate(rows[1:], 2):
    for field in r[:2]:
        for ch in field:
            if ch in bad or ch == '\u0640':
                print(i, hex(ord(ch)), '|', field[:200])
                break