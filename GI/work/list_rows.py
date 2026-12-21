import csv
path = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-diarrhea-and-constipation.csv'
rows = list(csv.DictReader(open(path, encoding='utf-8')))
for i, r in enumerate(rows):
    print(i, r['starred'], '|', r['question'])