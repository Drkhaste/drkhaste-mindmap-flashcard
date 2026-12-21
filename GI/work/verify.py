#!/usr/bin/env python3
# Usage: python3 work/verify.py <lesson-slug>
import csv, os, re, sys

BASE = '/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI'
WORK = os.path.join(BASE, 'work')

def read_topics(slug):
    p = os.path.join(WORK, slug + '.topics.txt')
    topics = []
    for line in open(p, encoding='utf-8'):
        m = re.match(r'^(\d+)\. (.*)$', line.rstrip('\n'))
        if m:
            topics.append(m.group(2).strip())
    return topics

def main(slug):
    topics = read_topics(slug)
    csv_path = os.path.join(BASE, f'flashcards-{slug}.csv')
    mm_path = os.path.join(BASE, f'mindmap-{slug}.md')
    issues = []
    print(f'=== {slug}: {len(topics)} topics ===')

    # ---------- CSV ----------
    if not os.path.exists(csv_path):
        issues.append('CSV MISSING')
        rows = []
    else:
        raw = open(csv_path, encoding='utf-8').read()
        if '\u0640' in raw:
            issues.append('CSV contains tatweel (U+0640)')
        for ch in ['\u064b', '\u064c', '\u064d', '\u064e', '\u064f', '\u0650', '\u0651', '\u0652']:
            if ch in raw:
                issues.append(f'CSV contains harakat {ch!r}')
        if re.search(r'<[A-Za-z][^>]*>', raw):
            issues.append('CSV contains HTML-like tags')
        lines = raw.splitlines()
        rows = list(csv.reader(lines))
        if not rows or rows[0] != ['topic', 'question', 'answer', 'starred']:
            issues.append(f'CSV header wrong: {rows[0] if rows else None}')
        body = rows[1:] if rows else []
        for i, r in enumerate(body, 2):
            if len(r) != 4:
                issues.append(f'CSV row {i} has {len(r)} fields: {r[:2]}')
                continue
            if r[3] not in ('0', '1'):
                issues.append(f'CSV row {i} bad starred {r[3]!r}')
            if len(r[1]) < 8 or len(r[2]) < 20:
                issues.append(f'CSV row {i} too short')
        counts = {t: 0 for t in topics}
        for r in body:
            if len(r) == 4 and r[0] in counts:
                counts[r[0]] += 1
            elif len(r) == 4:
                issues.append(f'CSV unknown topic: {r[0][:60]!r}')
        for t in topics:
            if counts[t] == 0:
                issues.append(f'CSV topic has 0 cards: {t[:70]}')
            elif counts[t] < 6:
                issues.append(f'CSV topic has only {counts[t]} cards: {t[:70]}')
        # duplicate normalized questions
        seen = {}
        for i, r in enumerate(body, 2):
            if len(r) == 4:
                q = re.sub(r'\s+', ' ', r[1]).lower()
                if q in seen:
                    issues.append(f'CSV duplicate question rows {seen[q]} and {i}: {q[:80]}')
                seen[q] = i
        stars = sum(1 for r in body if len(r) == 4 and r[3] == '1')
        print(f'CSV rows: {len(body)}; per-topic min/max: {min(counts.values())}/{max(counts.values())}; starred: {stars}')
        print('Per-topic:', ', '.join(f'{i}:{c}' for i, c in enumerate(counts.values(), 1)))
        if len(lines) != len(body) + 1:
            issues.append('CSV has embedded newlines or blank physical lines')

    # ---------- Mindmap ----------
    if not os.path.exists(mm_path):
        issues.append('MINDMAP MISSING')
        return
    text = open(mm_path, encoding='utf-8').read()
    if re.search(r'<[A-Za-z][^>]*>', text):
        issues.append('MINDMAP contains HTML-like tags')
    if 'http://' in text or 'https://' in text:
        issues.append('MINDMAP contains a URL')
    if '![' in text:
        issues.append('MINDMAP contains image syntax')
    if '{md}' in text:
        issues.append('MINDMAP contains internal {md} marker')

    # topic markers
    marker_re = re.compile(r'^###\s*مبحث:\s*(.*)$', re.M)
    markers = [(m.start(), m.group(1).strip()) for m in marker_re.finditer(text)]
    if len(markers) != len(topics):
        issues.append(f'MINDMAP has {len(markers)} topic markers, expected {len(topics)}')
    for i, (pos, title) in enumerate(markers):
        if i < len(topics) and title != topics[i]:
            issues.append(f'MINDMAP topic {i+1} mismatch: {title[:70]!r} != {topics[i][:70]!r}')
    # per-topic map separators and roots
    boundaries = [p for p, _ in markers] + [len(text)]
    maps_total = 0
    for idx in range(len(markers)):
        seg = text[boundaries[idx]:boundaries[idx + 1]]
        maps = re.findall(r'^--- نقشه:.*\|\s*(both|single)\s*$', seg, re.M)
        maps_total += len(maps)
        if not maps:
            issues.append(f'Topic {idx+1} has no map: {topics[idx][:70]}')
        roots = re.findall(r'^#\s+(.+)$', seg, re.M)
        if len(roots) != len(maps):
            issues.append(f'Topic {idx+1}: {len(roots)} roots for {len(maps)} maps')
        # heading levels inside segment
        levels = [(m.start(), len(m.group(1))) for m in re.finditer(r'^(#{1,6})\s+', seg, re.M)]
        for j in range(1, len(levels)):
            if levels[j][1] > levels[j - 1][1] + 1:
                issues.append(f'Topic {idx+1}: heading level jump {levels[j-1][1]} -> {levels[j][1]} near {seg[levels[j][0]:levels[j][0]+60]!r}')
    print(f'Mindmap maps: {maps_total}; chars: {len(text)}')

    if issues:
        print('\nISSUES:')
        for x in issues:
            print(' -', x)
        sys.exit(1)
    print('\nOK: no structural issues detected.')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '')
