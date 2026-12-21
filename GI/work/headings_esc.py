import re
base='/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/'
src=open(base+'work/esophageal-diseases.source.md', encoding='utf-8').read()
lines=src.splitlines()
cur=None
for i,l in enumerate(lines,1):
    if l.startswith('### TOPIC') or l.startswith('#### SECTION'):
        print(i, repr(l[:200]))
