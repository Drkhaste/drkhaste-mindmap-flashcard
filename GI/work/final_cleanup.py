import csv
import os
import sys

BASE = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI'
SLUGGS = [
    'acute-liver-failure', 'acute-viral-hepatitis', 'bilirubin-metabolism',
    'diarrhea-and-constipation', 'esophageal-diseases', 'gallbladder-disorders',
    'gastrointestinal-cancers', 'gi-bleeding', 'inflammatory-bowel-disease',
    'irritable-bowel-syndrome', 'jaundice', 'liver-cirrhosis', 'liver-diseases',
    'malabsorption-gi-disorders', 'pancreatic-diseases', 'peptic-ulcer',
]

ZERO_WIDTH = {'\u200b', '\ufeff'}


def clean_text(s):
    out = []
    for ch in s:
        if ch in ZERO_WIDTH:
            continue
        if ch == '\u0640' or '\u064b' <= ch <= '\u0652':
            continue
        out.append(ch)
    return ''.join(out)


def clean_csv(path):
    with open(path, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))
    cleaned = [[clean_text(c) for c in row] for row in rows]
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
        w.writerows(cleaned)
    return len(rows) - 1


def clean_text_file(path):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    cleaned = clean_text(text)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(cleaned)
    return len(text) - len(cleaned)


if __name__ == '__main__':
    targets = sys.argv[1:] or SLUGGS
    for slug in targets:
        csv_path = os.path.join(BASE, f'flashcards-{slug}.csv')
        mm_path = os.path.join(BASE, f'mindmap-{slug}.md')
        n_csv = clean_csv(csv_path) if os.path.exists(csv_path) else 0
        n_mm = clean_text_file(mm_path) if os.path.exists(mm_path) else 0
        print(f'{slug:42} csv_rows={n_csv:4} mm_chars_removed={n_mm}')
