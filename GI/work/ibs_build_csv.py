# -*- coding: utf-8 -*-
"""Assemble and validate the IBS flashcards CSV."""
import csv
import os
import sys
import importlib.util

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
OUT = os.path.join(BASE, "flashcards-irritable-bowel-syndrome.csv")
TOPICS_FILE = os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ROWS


def load_topics():
    titles = []
    with open(TOPICS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line[0].isdigit() and ". " in line[:6]:
                titles.append(line.split(". ", 1)[1])
    return titles


def clean(text):
    """Remove forbidden markups (tatweel/harakat) and tidy spacing."""
    for ch in ("\u0640", "\u0670"):
        text = text.replace(ch, "")
    for cp in range(0x064B, 0x0660):
        text = text.replace(chr(cp), "")
    text = text.replace(" ـ ", " - ")
    text = text.replace("  ", " ")
    return text.strip()


def main():
    rows = []
    rows += load(os.path.join(BASE, "work", "ibs_rows_1.py"), "ibs_rows_1")
    rows += load(os.path.join(BASE, "work", "ibs_rows_2.py"), "ibs_rows_2")
    rows += load(os.path.join(BASE, "work", "ibs_rows_3.py"), "ibs_rows_3")
    rows = [(t, clean(q), clean(a), s) for (t, q, a, s) in rows]

    # Curation pass: only truly high-yield items stay starred (~20% of cards).
    keep_stars = {4, 13, 14, 15, 19, 25, 35, 36, 37, 43, 53, 58, 64, 65,
                  66, 69, 71, 72, 73, 77, 81, 83, 88, 101, 103, 108, 109}

    topics = load_topics()
    assert len(topics) == 11, len(topics)

    def norm(s):
        return s.replace("\u0626", "\u06cc").replace("  ", " ").strip()

    rows = [(next((t for t in topics if norm(t) == norm(topic)), topic), q, a,
             (1 if (i in keep_stars) else 0))
            for i, (topic, q, a, s) in enumerate(rows, start=1)]

    topics = load_topics()
    assert len(topics) == 11, len(topics)

    problems = []
    seen_q = {}
    per_topic = {}
    for i, (topic, q, a, star) in enumerate(rows, start=1):
        if topic not in topics:
            problems.append(f"row {i}: unknown topic {topic!r}")
        if not isinstance(q, str) or not q.strip():
            problems.append(f"row {i}: empty question")
        if not isinstance(a, str) or not a.strip():
            problems.append(f"row {i}: empty answer")
        if star not in (0, 1):
            problems.append(f"row {i}: bad star {star!r}")
        key = q.strip()
        if key in seen_q:
            problems.append(f"row {i}: duplicate question of row {seen_q[key]}: {key!r}")
        seen_q[key] = i
        per_topic[topic] = per_topic.get(topic, 0) + 1
        for field in (q, a):
            if any(ch in field for ch in ['"', "\n", "\r"]):
                problems.append(f"row {i}: quote/newline in field")

    # forbidden characters
    bad_chars = {c: [] for c in ["\u0640", "\u064b", "\u064c", "\u064d", "\u064e",
                                "\u064f", "\u0650", "\u0651", "\u0652", "\u0653",
                                "\u0654", "\u0655", "\u0656", "\u0657", "\u0658",
                                "\u0659", "\u065a", "\u065b", "\u065c", "\u065d",
                                "\u065e", "\u065f", "\u0670"]}
    for i, (topic, q, a, star) in enumerate(rows, start=1):
        for field in (q, a):
            for ch in bad_chars:
                if ch in field:
                    bad_chars[ch].append(i)
    for ch, idxs in bad_chars.items():
        if idxs:
            problems.append(f"forbidden char U+{ord(ch):04X} in rows {idxs}")

    for i, (topic, q, a, star) in enumerate(rows, start=1):
        blob = q + " " + a
        if "<" in blob or ">" in blob:
            problems.append(f"row {i}: possible HTML/angle bracket")
        if "http" in blob.lower() or "www." in blob.lower():
            problems.append(f"row {i}: URL present")

    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(" -", p)
        sys.exit(1)

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["topic", "question", "answer", "starred"])
        for topic, q, a, star in rows:
            w.writerow([topic, q, a, star])

    print(f"written {OUT}")
    print(f"total rows: {len(rows)}")
    print(f"starred: {sum(r[3] for r in rows)} ({100.0*sum(r[3] for r in rows)/len(rows):.1f}%)")
    print()
    for t in topics:
        n = per_topic.get(t, 0)
        print(f"{n:2d}  {t}")
    missing = [t for t in topics if per_topic.get(t, 0) == 0]
    if missing:
        print("MISSING TOPICS:", missing)
        sys.exit(1)


if __name__ == "__main__":
    main()
