import csv
import sys

path = sys.argv[1]
rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
out = []
for row in rows:
    cleaned = []
    for cell in row:
        cleaned.append(''.join(
            ch for ch in cell
            if ch != '\u0640' and not ('\u064b' <= ch <= '\u0652')
        ))
    out.append(cleaned)
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerows(out)
print(f'cleaned {path}: {len(rows)} rows')
