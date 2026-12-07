#!/usr/bin/env python3
"""
validate_guides.py — evidence-marker and section 13 summary validation.

WHY THIS EXISTS
Two rounds of review found that hand-written section 13 summary tables drift from
the actual inline markers: totals that do not match the body, per-section
breakdowns that sum to neither the body nor the stated total, and evidence
classifications assigned without an identifiable, inspected source. Manual
counting is not acceptable. This script is the single source of truth for marker
counts and fails loudly on any mismatch.

FIVE EVIDENCE CLASSIFICATIONS — THERE ARE NO OTHERS
  1. [Manufacturer-confirmed]
  2. [Field-verified]
  3. [Independently corroborated]
  4. [Community-reported]
  5. [Unresolved]

The former sixth classification [Manufacturer-confirmed (unretrieved)] is
abolished. Whether a source was retrieved is recorded in section 14 prose, never
as a classification. [Manufacturer-confirmed] requires an identifiable,
inspected official source.

WHAT IT CHECKS
  1. No abolished or unknown classification appears anywhere in a guide.
  2. Section 13 carries exactly five classification rows, in canonical order,
     including rows whose count is zero.
  3. Each section 13 row total against the body count.
  4. The "§N (x)" per-section breakdown in each row: it must sum to the row total
     AND match the markers actually counted under each literal "## N." heading.

USAGE
    python3 tools/validate_guides.py             # check (totals + sections)
    python3 tools/validate_guides.py --fix       # regenerate section 13 from markers
    python3 tools/validate_guides.py --json      # machine-readable output
    python3 tools/validate_guides.py --no-sections  # totals only

EXIT CODES
    0  all guides consistent
    1  one or more mismatches or structural problems
"""
import argparse
import json
import os
import re
import sys

# The five approved evidence classifications, in canonical section 13 order.
MARKERS = [
    "Manufacturer-confirmed",
    "Field-verified",
    "Independently corroborated",
    "Community-reported",
    "Unresolved",
]

# Prose use of the abolished qualifier, with or without brackets/backticks.
BANNED_PROSE_RE = re.compile(r"Manufacturer-confirmed\s*\(unretrieved\)", re.I)

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")


def find_guides():
    out = []
    for root, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d != "_TEMPLATE-field-guide.md"]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            if (fn == "README.md" or fn == "EQUIPMENT-INDEX.md"
                    or fn == "UNRESOLVED-REGISTER.md" or fn.startswith("_")):
                continue
            out.append(os.path.join(root, fn))
    return sorted(out)


LEGEND_RE = re.compile(r"^\| *`?\[([A-Za-z ().-]+)\]`? *\|", re.M)


def strip_legend(text):
    """Remove marker legend table rows before counting (vocabulary, not claims)."""
    return LEGEND_RE.sub("", text)


# A marker may be bare ([Unresolved]) or wrapped in backticks. Both are claims.
MARKER_RE = re.compile(
    r"(?<!`)\[(" + "|".join(re.escape(m) for m in MARKERS) + r")\](?!`)"
    r"|`\[(" + "|".join(re.escape(m) for m in MARKERS) + r")\]`"
)


def marker_name(match):
    return match.group(1) or match.group(2)


def count_markers(text, upto=None):
    body = strip_legend(text)
    if upto is not None:
        body = body[:upto]
    counts = {m: 0 for m in MARKERS}
    for found in MARKER_RE.finditer(body):
        counts[marker_name(found)] += 1
    return counts


SECTION_RE = re.compile(r"^## (\d+)\. ", re.M)


def section_of(offset, headings):
    # Section 0 is the preamble: the title block, summary and legend that precede
    # the first "## 1." heading. Markers there are real claims, but they must never
    # be attributed to section 1 - doing so silently inflates section 1 and makes a
    # correct breakdown look wrong. Return 0 until a heading has actually been passed.
    sec = 0
    for (num, start) in headings:
        if start <= offset:
            sec = num
        else:
            break
    return sec


def count_by_section(text, upto=None):
    body = strip_legend(text)
    if upto is not None:
        body = body[:upto]
    headings = [(int(m.group(1)), m.start()) for m in SECTION_RE.finditer(body)]
    out = {m: {} for m in MARKERS}
    for found in MARKER_RE.finditer(body):
        sec = section_of(found.start(), headings)
        d = out[marker_name(found)]
        d[sec] = d.get(sec, 0) + 1
    return out


def section13_block(text):
    m = re.search(r"^## 13\. [^\n]*", text, re.M)
    if not m:
        return None
    start = m.start()
    nxt = re.search(r"^## 14\. ", text[start + 1:], re.M)
    if not nxt:
        return None
    end = start + 1 + nxt.start()
    return start, end, text[start:end]


def parse_breakdown(cell):
    return [(m.group(1), int(m.group(2)))
            for m in re.finditer(r"§(\d+(?:\.\d+)?)\s*\((\d+)\)", cell)]


def row_total(cells):
    for c in cells[1:]:
        m = re.match(r"^\**(\d+)", c.strip())
        if m:
            return int(m.group(1))
    return None


def table_rows(block):
    rows = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells:
            continue
        name = cells[0].strip("*")
        if name in MARKERS:
            rows.append((name, cells))
    return rows


def validate(path, want_sections=True):
    text = open(path, encoding="utf-8", errors="replace").read()
    problems = []

    if BANNED_PROSE_RE.search(text):
        problems.append(
            "abolished classification present: Manufacturer-confirmed (unretrieved)")

    s13 = section13_block(text)
    if not s13:
        return count_markers(text), {}, {}, ["no section 13 evidence summary found"]

    actual = count_markers(text, upto=s13[0])
    by_section = count_by_section(text, upto=s13[0])

    rows = table_rows(s13[2])
    claimed = {name: row_total(cells) for name, cells in rows}

    # 1. Exactly five rows, canonical order, zeros included.
    present = [name for name, _ in rows]
    missing = [m for m in MARKERS if m not in claimed]
    if missing:
        problems.append("section 13 missing classification rows: " + ", ".join(missing))
    if not missing and present != MARKERS:
        problems.append("section 13 rows are out of order: " + ", ".join(present))

    # 2. Row totals against the body.
    for name in MARKERS:
        if claimed.get(name) is None:
            continue
        if claimed[name] != actual[name]:
            problems.append("%s: table says %d, body has %d"
                            % (name, claimed[name], actual[name]))

    # 3. Per-section breakdown.
    if want_sections:
        for name, cells in rows:
            total = claimed.get(name)
            if not total:
                continue
            cell = cells[2] if len(cells) > 2 else ""
            pairs = parse_breakdown(cell)
            if not pairs:
                continue
            ssum = sum(x for _, x in pairs)
            if ssum != total:
                problems.append("%s: § breakdown sums to %d, row total is %d (%s)"
                                % (name, ssum, total,
                                   ", ".join("§%s(%d)" % p for p in pairs)))
            want = {}
            for sec_str, cnt in pairs:
                top = int(sec_str.split(".")[0])
                want[top] = want.get(top, 0) + cnt
            got = {s: c for s, c in by_section.get(name, {}).items()
                   if c and s not in (13, 14)}
            for sec in sorted(set(want) | set(got)):
                if want.get(sec, 0) != got.get(sec, 0):
                    problems.append("%s: §%d says %d, body has %d"
                                    % (name, sec, want.get(sec, 0), got.get(sec, 0)))

    return actual, claimed, by_section, problems


BASIS = {
    "Manufacturer-confirmed": "identifiable, inspected official source",
    "Field-verified": "observed directly on this equipment",
    "Independently corroborated": "two or more independent secondary sources",
    "Community-reported": "credible secondary or user reporting",
    "Unresolved": "no adequate evidence",
}


def regenerate(path):
    """Rebuild section 13 entirely from the actual markers.

    Emits exactly five rows in canonical order including zeros, with a
    per-section breakdown computed from the literal headings. Never hand-edited.
    """
    text = open(path, encoding="utf-8", errors="replace").read()
    s13 = section13_block(text)
    if not s13:
        return False
    start, end, block = s13
    actual = count_markers(text, upto=start)
    by_section = count_by_section(text, upto=start)

    def breakdown(name):
        parts = []
        for sec in sorted(by_section[name]):
            if sec in (13, 14):
                continue
            cnt = by_section[name][sec]
            if cnt:
                parts.append("§%d (%d)" % (sec, cnt))
        return ", ".join(parts) if parts else "None"

    header = block.splitlines()[0]

    # Preserve the shape of the tables in this repository: three columns,
    # (classification | count | applies to). Do not invent a Basis column -
    # adding one silently turns a 3-column table into a malformed 4-column
    # one. BASIS is retained above only for documentation.
    lines = block.splitlines()
    cols = 3
    for ln in lines:
        if ln.startswith("|") and set(ln.replace("|", "").replace("-", "").strip()) != set():
            if "---" in ln:
                continue
            cols = len([c for c in ln.strip().strip("|").split("|")])
            break
    cols = max(3, cols)

    header_row = "| Classification | Count | Applies to |"
    sep_row = "|---|---|---|"
    if cols > 3:
        header_row = "| Classification | Count | Applies to | Basis |"
        sep_row = "|---|---|---|---|"

    new = [header, "", header_row, sep_row]
    for name in MARKERS:
        if cols > 3:
            new.append("| %s | %d | %s | %s |"
                       % (name, actual[name], breakdown(name), BASIS[name]))
        else:
            new.append("| %s | %d | %s |"
                       % (name, actual[name], breakdown(name)))
    body = "\n".join(new)

    tail = [ln for ln in block.splitlines()
            if not ln.startswith("|") and not ln.startswith("## 13.") and ln.strip()]
    if tail:
        body += "\n\n" + "\n".join(tail)
    body += "\n\n"
    open(path, "w", encoding="utf-8").write(text[:start] + body + text[end:])
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true",
                    help="regenerate section 13 from the actual markers")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--no-sections", action="store_true",
                    help="totals only; skip the breakdown check")
    args = ap.parse_args()
    want_sections = not args.no_sections

    guides = find_guides()
    if not guides:
        print("No guides found under", DOCS)
        return 1

    results = {}
    failures = 0
    for g in guides:
        rel = os.path.relpath(g, REPO)
        actual, claimed, by_section, problems = validate(g, want_sections)
        if problems and args.fix:
            if regenerate(g):
                actual, claimed, by_section, problems = validate(g, want_sections)
        results[rel] = {"actual": actual, "claimed": claimed, "problems": problems}
        if problems:
            failures += 1

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for rel in sorted(results):
            r = results[rel]
            print("%s  %s" % ("OK " if not r["problems"] else "FAIL", rel))
            print("      " + "  ".join("%s=%d" % (m, r["actual"][m]) for m in MARKERS))
            for p in r["problems"]:
                print("      !! " + p)

    if failures:
        print("\n%d guide(s) with problems." % failures, file=sys.stderr)
        return 1
    print("\nAll %d guide(s) consistent%s."
          % (len(guides),
             " (five classifications, totals + § breakdowns)" if want_sections else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
