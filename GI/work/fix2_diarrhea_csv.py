import csv, io, re, sys

path = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-diarrhea-and-constipation.csv'
correct_topic = 'اسهال ناشی از Clostridioides difficile'
bad_topic = 'اسهال ناشی from Clostridioides difficile'

rows = list(csv.DictReader(open(path, encoding='utf-8')))

golden_idx = {5, 8, 16, 20, 22, 25, 26, 28, 31, 33, 35, 38, 39, 40, 44, 49,
              55, 56, 57, 60, 64, 66, 74, 76, 86, 87, 91, 94, 97, 107,
              117, 123, 125, 132, 135, 149, 153, 163, 166, 175, 178, 180}

drop_idx = {17, 30, 59, 61, 62, 63, 72, 143, 144, 155,
            162, 164, 170, 172, 174, 177, 179, 183}

def norm(s):
    for ch in ('\u200c', '\u200d', '\u0640', '\u064b', '\u0650', '\u0651'):
        s = s.replace(ch, '')
    return re.sub(r'\s+', ' ', s).strip()

out_rows = []
for i, r in enumerate(rows):
    if i in drop_idx:
        continue
    if r['topic'] == bad_topic:
        r['topic'] = correct_topic
    for f in ('topic', 'question', 'answer'):
        for ch in ('\u064b', '\u0650', '\u0651', '\u0640'):
            r[f] = r[f].replace(ch, '')
    r['starred'] = '1' if i in golden_idx else '0'
    out_rows.append(r)

assert len(out_rows) == 166, len(out_rows)
print('starred:', sum(1 for r in out_rows if r['starred'] == '1'))
print('star pct: %.1f' % (100.0 * sum(1 for r in out_rows if r['starred'] == '1') / len(out_rows)))

out = io.StringIO()
w = csv.writer(out, lineterminator='\n')
w.writerow(['topic', 'question', 'answer', 'starred'])
for r in out_rows:
    w.writerow([r['topic'], r['question'], r['answer'], r['starred']])
open(path, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('written')