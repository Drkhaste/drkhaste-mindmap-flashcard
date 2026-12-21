import csv, re, os
BASE = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI'
rows = list(csv.reader(open(os.path.join(BASE, 'flashcards-gallbladder-disorders.csv'), encoding='utf-8')))[1:]
print('rows', len(rows))
print('starred', sum(1 for r in rows if r[3] == '1'))
long_sents = []
md = []
for i, r in enumerate(rows, 2):
    a = r[2]
    n = len(re.findall(r'[.?!](?:\s|$)', a))
    if n > 3:
        long_sents.append((i, n, r[1][:60], a[-120:]))
    for ch in ['*', '#', '|', '`', '<', '>']:
        if ch in r[1] or ch in r[2]:
            md.append((i, ch, r[1][:50]))
print('answers with >3 sentence marks:', len(long_sents))
for x in long_sents[:12]:
    print(' ', x[0], x[1], x[2], '||', x[3][-80:])
print('markdown-ish chars in fields:', len(md))
for x in md[:10]:
    print(' ', x)
print('max answer chars', max(len(r[2]) for r in rows))
print('max question chars', max(len(r[1]) for r in rows))
print('min answer chars', min(len(r[2]) for r in rows))