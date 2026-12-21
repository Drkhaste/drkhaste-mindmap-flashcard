# -*- coding: utf-8 -*-
import io
p = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work/build_d.py'
s = io.open(p, encoding='utf-8').read()
print('fpressure', s.count('fpressure'))
print('علمم', s.count('علمم'))
print('arabic yeh count', s.count('\u064a'))
print('persian yeh count', s.count('\u06cc'))