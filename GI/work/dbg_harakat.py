import csv, unicodedata, collections
p = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-diarrhea-and-constipation.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8')))
harakat = set('\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656')
cnt = collections.Counter()
ex = {}
for r in rows:
    for f in ('topic', 'question', 'answer'):
        for ch in r[f]:
            if ch in harakat:
                cnt[(hex(ord(ch)), unicodedata.name(ch, '?'))] += 1
                ex.setdefault((hex(ord(ch)), unicodedata.name(ch, '?')), r['question'][:50])
print(cnt)
print(ex)
# topic with 'from'
print([r['topic'] for r in rows if 'from' in r['topic']][:12])
print('n from-rows:', sum(1 for r in rows if 'from' in r['topic']))
# what chars exist near harakat? print ord of 'چیه' etc
print([hex(ord(c)) for c in 'چیه'])