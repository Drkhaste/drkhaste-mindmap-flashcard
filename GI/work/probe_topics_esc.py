import io, re, unicodedata
base='/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/'
t=open(base+'work/esophageal-diseases.topics.txt', encoding='utf-8').read()
print('=== topics.txt raw lines ===')
for line in t.splitlines():
    if re.match(r'^\d+\.', line):
        print(repr(line))
print()
src=open(base+'work/esophageal-diseases.source.md', encoding='utf-8').read()
print('=== source size', len(src))
lines=src.splitlines()
print('first 40 lines:')
for l in lines[:40]: print(repr(l[:200]))
