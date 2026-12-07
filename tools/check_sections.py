#!/usr/bin/env python3
"""
check_sections.py - independent section-level verification of section 13.

WHY: validate_guides.py checks section 13 totals against a whole-body count and
the "§N (x)" breakdown. This script exists as an INDEPENDENT second opinion and
must not share code with it — a second validator with the same bug is worthless.
It does the work differently: it splits the document into literal "## N." sections,
counts markers per section, and compares each section 13 figure to the section
count it actually came from.

FIVE CLASSIFICATIONS, NO SIXTH. This script fails a guide that:
  1. contains the abolished classification [Manufacturer-confirmed (unretrieved)]
  2. lacks any of the five section 13 rows, including zero-count rows
  3. has rows out of canonical order
  4. has a row total that disagrees with the body
  5. has a per-section figure that disagrees with the section it names

USAGE: python3 tools/check_sections.py [--verbose]
EXIT:  0 all consistent, 1 problems
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MARKERS = ["Manufacturer-confirmed", "Field-verified",
           "Independently corroborated", "Community-reported", "Unresolved"]

MARKER_RE = re.compile(r"\[(" + "|".join(re.escape(m) for m in MARKERS) + r")\]")
ABOLISHED_RE = re.compile(r"Manufacturer-confirmed\s*\(unretrieved\)", re.I)
SECTION_RE = re.compile(r"^## (?:(\d+)\.)\s", re.M)
# Accept both "Section 1 (9)" and "§1 (9)" breakdown spellings.
BREAKDOWN_RE = re.compile(r"(?:[Ss]ection|§)\s*(\d+)\s*\((\d+)\)")

LEGEND_RE = re.compile(r"^\| *`?\[[A-Za-z ().-]+\]`? *\|.*$", re.M)


def find_guides():
    out = []
    for root, dirs, files in os.walk(os.path.join(REPO, "docs")):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            if fn == "README.md" or fn.startswith("_"):
                continue
            out.append(os.path.join(root, fn))
    return sorted(out)


def split_sections(text):
    """Return {section_number: text} for body sections before section 13.

    Section 0 holds everything before the first "## 1." heading - the title
    block, summary and legend. Markers there are real claims, so dropping them
    undercounts the body and produces false failures. Section 0 is counted but
    never matched against a breakdown, because no guide attributes claims to it.
    """
    s13 = text.find("## 13.")
    body = text[:s13] if s13 != -1 else text
    body = LEGEND_RE.sub("", body)
    marks = [(m.group(1), m.start()) for m in SECTION_RE.finditer(body)]
    out = {}
    if marks and marks[0][1] > 0:
        out[0] = body[:marks[0][1]]
    for i, (num, pos) in enumerate(marks):
        end = marks[i + 1][1] if i + 1 < len(marks) else len(body)
        out[int(num)] = body[pos:end]
    return out


def count(text):
    """{marker: count} within a chunk of text."""
    res = {m: 0 for m in MARKERS}
    for m in MARKER_RE.finditer(text):
        res[m.group(1)] += 1
    return res


def check(path, verbose):
    text = open(path, encoding="utf-8", errors="replace").read()

    problems = []

    # 0. The abolished sixth classification, anywhere, markers or prose.
    if ABOLISHED_RE.search(text):
        problems.append("abolished classification present: "
                        "Manufacturer-confirmed (unretrieved)")

    s13_start = text.find("## 13.")
    if s13_start == -1:
        return problems  # not a field guide; nothing further to check
    s14_start = text.find("## 14.")
    s13 = text[s13_start:s14_start if s14_start != -1 else len(text)]

    per_section = split_sections(text)
    body_counts = {num: count(sec) for num, sec in per_section.items()}
    totals = {m: sum(c[m] for c in body_counts.values()) for m in MARKERS}

    # 1. All five rows present, in canonical order.
    present = []
    for line in s13.splitlines():
        if not line.startswith("| "):
            continue
        name = line[2:].split("|")[0].strip().strip("*")
        if name in MARKERS:
            present.append(name)
    missing = [m for m in MARKERS if m not in present]
    if missing:
        problems.append("section 13 missing rows: " + ", ".join(missing))
    elif present != MARKERS:
        problems.append("section 13 rows out of order: " + ", ".join(present))

    # 2. Row totals and per-section figures.
    for marker in MARKERS:
        row = [l for l in s13.splitlines() if l.startswith("| " + marker)]
        if not row:
            continue
        line = row[0]
        total_m = re.match(r"^\| [^|]+ \| (\d+)", line)
        if total_m:
            claimed_total = int(total_m.group(1))
            if claimed_total != totals[marker]:
                problems.append("%s total: table=%d body=%d"
                                % (marker, claimed_total, totals[marker]))
        for snum, scount in BREAKDOWN_RE.findall(line):
            snum, claimed = int(snum), int(scount)
            actual = body_counts.get(snum, {}).get(marker, 0)
            if claimed != actual:
                problems.append("%s section %d: table=%d body=%d"
                                % (marker, snum, claimed, actual))

    if verbose:
        for marker in MARKERS:
            print("      %-28s %d" % (marker, totals[marker]))
    return problems


def main():
    verbose = "--verbose" in sys.argv
    guides = find_guides()
    bad = 0
    for g in guides:
        probs = check(g, verbose)
        rel = os.path.relpath(g, REPO)
        if probs:
            bad += 1
            print("FAIL " + rel)
            for p in probs:
                print("      " + p)
        else:
            print("OK   " + rel)
    print("")
    if bad:
        print("%d guide(s) with section 13 problems." % bad, file=sys.stderr)
        return 1
    print("All %d guide(s) have reproducible section 13 summaries "
          "(five classifications)." % len(guides))
    return 0


if __name__ == "__main__":
    sys.exit(main())
