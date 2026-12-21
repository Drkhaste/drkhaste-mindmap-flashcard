# -*- coding: utf-8 -*-
import unicodedata
print(unicodedata.category("\u200c"))
print(repr("می\u200cشه"))
import sys
sys.path.insert(0, "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/work")
import vh_build_csv as v
print(repr(v.clean("می\u200cشه")))
print(repr(v.clean("معمولاً")))