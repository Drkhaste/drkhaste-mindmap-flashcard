import csv, re, sys
path = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-diarrhea-and-constipation.csv'
rows = list(csv.DictReader(open(path, encoding='utf-8')))

def norm(s):
    for ch in ('\u200c', '\u200d', '\u0640', '\u064b', '\u0650', '\u0651'):
        s = s.replace(ch, '')
    return re.sub(r'\s+', ' ', s).strip()

for i, r in enumerate(rows):
    q = norm(r['question'])
    if any(k in q for k in ['تعریف میشن', 'علامت', 'PCR رو', 'اپیزود', 'وریدی ضرورت', 'استئاتوره داشت', 'کلسین', 'ملین']):
        print(i, '|', q[:120])
print('---- total', len(rows))