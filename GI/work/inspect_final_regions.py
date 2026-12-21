# -*- coding: utf-8 -*-
p = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI/mindmap-esophageal-diseases.md"
lines = open(p, encoding="utf-8").read().splitlines()
def show(a, b):
    print("=====", a, b)
    for i in range(a - 1, min(b, len(lines))):
        print(i + 1, lines[i][:110])
show(118, 150)
show(625, 650)
