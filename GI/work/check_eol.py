# -*- coding: utf-8 -*-
import os

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
for f in ["flashcards-irritable-bowel-syndrome.csv", "flashcards-malabsorption-gi-disorders.csv"]:
    p = os.path.join(BASE, f)
    b = open(p, "rb").read()
    print(f, "CRLF", b.count(b"\r\n"), "LF", b.count(b"\n"), "CR-only", b.count(b"\r") - b.count(b"\r\n"))