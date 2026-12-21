# -*- coding: utf-8 -*-
import ast, os, csv, collections

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
WORK = os.path.join(BASE, "work")

names = {}
intended = collections.Counter()
tot_int = collections.Counter()

def val(n):
    if isinstance(n, ast.Name):
        return names.get(n.id)
    if isinstance(n, ast.Constant):
        return n.value
    return ast.literal_eval(n)

for fn in sorted(os.listdir(WORK)):
    if not fn.startswith("build_gc_") or not fn.endswith(".py"):
        continue
    tree = ast.parse(open(os.path.join(WORK, fn), encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) and len(node.targets[0].id) <= 4:
                names[node.targets[0].id] = node.value.value
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "rows" for t in node.targets):
            for elt in node.value.elts:
                if isinstance(elt, ast.Tuple):
                    t = val(elt.elts[0])
                    intended[t] += int(val(elt.elts[-1]))
                    tot_int[t] += 1

raw = open(os.path.join(BASE, "flashcards-gastrointestinal-cancers.csv"), encoding="utf-8").read()
rows = list(csv.reader(raw.splitlines()))[1:]
actual = collections.Counter()
for r in rows:
    actual[r[0]] += int(r[3])

print("%-62s %6s %6s" % ("topic", "cards", "ones"))
for t in tot_int:
    print("%-62s %6d %6d" % (t[:60], tot_int[t], intended[t]))
print("TOTAL cards", sum(tot_int.values()), "ones", sum(intended.values()))
print("CSV rows", len(rows), "ones", sum(actual.values()))
