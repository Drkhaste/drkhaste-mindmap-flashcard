import csv, collections, re
p = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-diarrhea-and-constipation.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8')))
marks = {'\u064b': 'fathatan', '\u0650': 'kasra', '\u0651': 'shadda'}
ctx = collections.Counter()
for r in rows:
    for f in ('topic', 'question', 'answer'):
        s = r[f]
        for m in re.finditer('[\u064b\u0650\u0651]', s):
            a = max(0, m.start() - 18)
            b = min(len(s), m.end() + 18)
            print(repr(s[a:b]), '->', marks[m.group()])