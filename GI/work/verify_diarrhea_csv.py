import csv, collections, re, sys, os

base = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI'
csvp = os.path.join(base, 'flashcards-diarrhea-and-constipation.csv')
txtp = os.path.join(base, 'work', 'diarrhea-and-constipation.topics.txt')

topics = []
for line in open(txtp, encoding='utf-8').read().splitlines():
    m = re.match(r'^\d+\.\s+(.*)$', line)
    if m:
        topics.append(m.group(1).strip())

raw = open(csvp, encoding='utf-8').read()
rows = list(csv.DictReader(raw.splitlines(True)))
print('header:', list(rows[0].keys()) if rows else 'NONE')
print('data rows:', len(rows))

problems = []

# exact 4 columns per row / header
with open(csvp, encoding='utf-8', newline='') as f:
    rd = csv.reader(f)
    hdr = next(rd)
    if hdr != ['topic', 'question', 'answer', 'starred']:
        problems.append('BAD HEADER: %r' % (hdr,))
    for i, r in enumerate(rd, start=2):
        if len(r) != 4:
            problems.append('BAD FIELD COUNT line %d: %d' % (i, len(r)))

counts = collections.Counter(r['topic'] for r in rows)
for t in topics:
    print('%3d  %s' % (counts[t], t))
print('rows per topic total:', sum(counts.values()))
print('topic values not in list:', [k for k in counts if k not in topics])

dup = [q for q, n in collections.Counter(r['question'] for r in rows).items() if n > 1]
print('duplicate questions:', len(dup))
for d in dup[:10]:
    print('  DUP:', d)

empty = [r['question'] for r in rows if not r['answer'].strip() or len(r['answer'].strip()) < 10]
print('answers too short/empty:', len(empty))

# forbidden chars
tatweel = '\u0640'
harakat = set('\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0653\u0654\u0655\u0656')
bad = []
for r in rows:
    for f in ('topic', 'question', 'answer'):
        v = r[f]
        if tatweel in v:
            bad.append(('tatweel', r['question'][:40], f))
        if any(ch in harakat for ch in v):
            bad.append(('harakat', r['question'][:40], f))
        if '<' in v or '>' in v or 'http' in v.lower() or '!' in v and '[' in v:
            bad.append(('html/markdown', r['question'][:40], f))
print('forbidden chars:', len(bad))
for b in bad[:10]:
    print('  ', b)

# one-word / very short answers
short = [r['question'] for r in rows if len(r['answer'].split()) < 5]
print('answers with <5 words:', len(short))
for s in short[:10]:
    print('  SHORT:', s)

print('starred:', collections.Counter(r['starred'] for r in rows))
print('starred pct: %.1f' % (100.0 * sum(1 for r in rows if r['starred'] == '1') / max(1, len(rows))))
print('problem count:', len(problems))
for p in problems[:20]:
    print('  PROBLEM:', p)