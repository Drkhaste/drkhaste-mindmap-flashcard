import csv, io, collections
p='/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/flashcards-esophageal-diseases.csv'
raw=open(p,'rb').read()
print('first 300 bytes:', raw[:300])
print('has CRLF:', b'\r\n' in raw[:2000])
print('line1:', raw.split(b'\n')[0][:200])
print('BOM:', raw[:3])
with open(p, encoding='utf-8', newline='') as f:
    rows=list(csv.reader(f))
print('rows incl header:', len(rows))
print('row0:', rows[0])
print('row1:', rows[1])
print('any 3-col rows:', [i for i,r in enumerate(rows) if len(r)!=4][:10])
c=collections.Counter(r[0] for r in rows[1:])
print('top counts:', c.most_common(12))
print('distinct topics:', len(c))
