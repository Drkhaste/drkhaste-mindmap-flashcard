# -*- coding: utf-8 -*-
"""Assemble and validate the IBS mind map (MML v2)."""
import os
import re
import sys

BASE = "/home/drkhaste/Documents/drkhaste-mindmap-flashcard/GI"
PARTS = ["ibs_mm_1.md", "ibs_mm_2.md", "ibs_mm_3.md", "ibs_mm_4.md"]
OUT = os.path.join(BASE, "mindmap-irritable-bowel-syndrome.md")
TOPICS_FILE = os.path.join(BASE, "work", "irritable-bowel-syndrome.topics.txt")

FORBIDDEN = set(range(0x0640, 0x0641)) | set(range(0x064B, 0x0660)) | {0x0670}


def clean(text):
    text = text.replace(" ـ ", " - ")
    for ch in ("\u0640", "\u0670"):
        text = text.replace(ch, "")
    for cp in range(0x064B, 0x0660):
        text = text.replace(chr(cp), "")
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    lines = text.splitlines()
    out = []
    for ln in lines:
        if out and re.match(r"^(#{1,6}\s|--- نقشه:)", ln) and out[-1].strip() != "":
            out.append("")
        out.append(ln)
    return ("\n".join(out)).strip("\n") + "\n"


def load_topics():
    titles = []
    with open(TOPICS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and line[0].isdigit() and ". " in line[:6]:
                titles.append(line.split(". ", 1)[1])
    return titles


def main():
    chunks = []
    for p in PARTS:
        path = os.path.join(BASE, "work", "parts", p)
        with open(path, encoding="utf-8") as f:
            chunks.append(clean(f.read()))
    text = "\n".join(chunks).strip("\n") + "\n"

    topics = load_topics()

    # Keep only the eleven real topic markers; drop sub-topic separators.
    def norm(s):
        return s.replace("\u0626", "\u06cc").replace("  ", " ").strip()

    out_lines = []
    expected = 0
    for ln in text.splitlines():
        if ln.startswith("### مبحث:"):
            title = ln[len("### مبحث:"):].strip()
            if expected < len(topics) and norm(title) == norm(topics[expected]):
                out_lines.append("### مبحث: " + topics[expected])
                expected += 1
            continue
        out_lines.append(ln)
    text = "\n".join(out_lines).rstrip("\n") + "\n"
    text = re.sub(r"\n{3,}", "\n\n", text)
    problems = []

    if not text.startswith("### مبحث:"):
        problems.append("file does not start with a topic line")

    topic_lines = [ln for ln in text.splitlines() if ln.startswith("### مبحث:")]
    if len(topic_lines) != 11:
        problems.append(f"expected 11 topic lines, got {len(topic_lines)}")
    got_topics = [ln[len("### مبحث:"):].strip() for ln in topic_lines]
    if got_topics != topics:
        problems.append("topic titles/order mismatch")
        for a, b in zip(got_topics, topics):
            if a != b:
                problems.append(f"  got: {a!r}\n  want: {b!r}")

    maps = re.findall(r"^--- نقشه: (.+) \| (both|single)\s*$", text, flags=re.M)
    if not maps:
        problems.append("no map separators found")
    if any(m[1] != "both" for m in maps):
        problems.append("a map is not 'both'")

    # heading structure per map
    lines = text.splitlines()
    map_starts = [i for i, ln in enumerate(lines) if ln.startswith("--- نقشه:")]
    for n, start in enumerate(map_starts):
        end = map_starts[n + 1] if n + 1 < len(map_starts) else len(lines)
        block = lines[start + 1:end]
        roots = [ln for ln in block if re.match(r"^# ", ln)]
        if len(roots) != 1:
            problems.append(f"map {n+1}: {len(roots)} root headings")
        prev = None
        depth = 0
        for ln in block:
            m = re.match(r"^(#{1,6})\s+(.*)$", ln)
            if not m:
                continue
            level = len(m.group(1))
            if prev is not None and level > prev + 1:
                problems.append(f"map {n+1}: level jump {prev} -> {level} at {m.group(2)[:40]!r}")
            if level > 6:
                problems.append(f"map {n+1}: heading deeper than h6: {m.group(2)[:40]!r}")
            prev = level
            depth = max(depth, level)
        if prev is not None and prev > 6:
            problems.append(f"map {n+1}: max depth {prev}")

    # forbidden content
    for bad in ("http", "https://", "www.", "![", "</", "<img", "<script", "<div"):
        if bad in text.lower():
            problems.append(f"forbidden marker present: {bad!r}")
    for ch in text:
        if ord(ch) in FORBIDDEN:
            problems.append(f"forbidden char U+{ord(ch):04X}")
            break

    # per-topic map counts
    current = None
    counts = {}
    for ln in lines:
        if ln.startswith("### مبحث:"):
            current = ln[len("### مبحث:"):].strip()
            counts[current] = 0
        elif ln.startswith("--- نقشه:") and current:
            counts[current] += 1

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)

    headings = re.findall(r"^(#{1,6})\s+", text, flags=re.M)
    print("written:", OUT)
    print("bytes:", os.path.getsize(OUT))
    print("topics:", len(topic_lines))
    print("maps:", len(maps))
    print("headings:", len(headings))
    print("nodes (excl. roots):", len(headings) - len(maps))
    print()
    for t in topics:
        print(f"{counts.get(t, 0)} map(s)  {t}")
    print()
    if problems:
        print("PROBLEMS:", len(problems))
        for p in problems[:40]:
            print(" -", p)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
