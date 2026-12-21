# -*- coding: utf-8 -*-
"""Independent verification of the IBS flashcards CSV (reads the file on disk)."""
import csv
import os
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
CSV_PATH = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
TOPICS_FILE = os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt")


def load_topics():
    titles = []
    with open(TOPICS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and line[0].isdigit() and ". " in line[:6]:
                titles.append(line.split(". ", 1)[1])
    return titles


def main():
    problems = []
    with open(CSV_PATH, encoding="utf-8", newline="") as f:
        raw = f.read()
    rows = list(csv.reader(raw.splitlines()))
    header, body = rows[0], rows[1:]

    if header != ["topic", "question", "answer", "starred"]:
        problems.append(f"bad header: {header}")
    if raw.startswith("\ufeff"):
        problems.append("BOM present")

    topics = load_topics()
    if len(topics) != 11:
        problems.append(f"expected 11 topics, got {len(topics)}")

    seen = {}
    per_topic = {t: 0 for t in topics}
    stars = 0
    forbidden = set(range(0x0640, 0x0641)) | set(range(0x064B, 0x0660)) | {0x0670}

    for n, row in enumerate(body, start=2):
        if len(row) != 4:
            problems.append(f"line {n}: {len(row)} fields instead of 4: {row[:2]}")
            continue
        topic, q, a, star = row
        if topic not in per_topic:
            problems.append(f"line {n}: unknown topic {topic!r}")
        else:
            per_topic[topic] += 1
        if not q.strip() or not a.strip():
            problems.append(f"line {n}: empty question/answer")
        if star not in ("0", "1"):
            problems.append(f"line {n}: bad starred value {star!r}")
        else:
            stars += int(star)
        if q in seen:
            problems.append(f"line {n}: duplicate question (also line {seen[q]}): {q!r}")
        seen[q] = n
        for field in (q, a):
            for ch in field:
                if ord(ch) in forbidden:
                    problems.append(f"line {n}: forbidden char U+{ord(ch):04X} in {field[:40]!r}")
            if "<" in field or ">" in field:
                problems.append(f"line {n}: angle bracket/HTML in field")
            low = field.lower()
            if "http" in low or "www." in low or ".com" in low:
                problems.append(f"line {n}: URL-like text")
            if "\u200b" in field:
                problems.append(f"line {n}: zero-width space")

    # sentence count sanity: answer should be 1-3 sentences
    import re
    for n, row in enumerate(body, start=2):
        if len(row) != 4:
            continue
        a = row[2]
        # count sentence terminators; tolerates lists without final period
        sents = len([x for x in re.split(r"(?<=[.!?])\s+", a.strip()) if x])
        if sents > 4:
            problems.append(f"line {n}: answer has {sents} sentence chunks")

    print("file:", CSV_PATH)
    print("bytes:", os.path.getsize(CSV_PATH))
    print("data rows:", len(body))
    print("starred:", stars, f"({100.0*stars/len(body):.1f}%)")
    print()
    for t in topics:
        print(f"{per_topic[t]:3d}  {t}")
    print()
    if problems:
        print("PROBLEMS:", len(problems))
        for p in problems[:40]:
            print(" -", p)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
