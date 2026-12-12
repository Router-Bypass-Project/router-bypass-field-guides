#!/usr/bin/env python3
"""rewrite_register.py -- regenerate the table in docs/UNRESOLVED-REGISTER.md.

Every guide under docs/*/ (not README, not _TEMPLATE, not the two top-level
index files) gets a row, in FG order taken from docs/EQUIPMENT-INDEX.md. No
hand-maintained list: a guide that exists on disk appears; a guide removed
from disk disappears only if its row is also removed from the index.

The Field reports column is preserved from the existing register where the
guide already has a row, and falls back to the number of field reports that
name the guide's FG number (field-reports/*.md, "FGnnn" in the body).

Counts come from the same measurement the section 13 tables use, so the
register cannot drift from the guides.

WARNING - THIS SCRIPT REWRITES docs/UNRESOLVED-REGISTER.md IN PLACE. It is a
build/generation step, not a validator. Review `git diff` before committing.
The read-only checks are validate_guides.py, check_sections.py,
check_structure.py and check_consistency.py.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")
REGISTER = os.path.join(DOCS, "UNRESOLVED-REGISTER.md")

MARKERS = ["Manufacturer-confirmed", "Field-verified", "Independently corroborated",
           "Community-reported", "Unresolved"]
MARKER_RE = re.compile(r"\[(?:" + "|".join(re.escape(m) for m in MARKERS) + r")\]")
LEGEND_RE = re.compile(r"^\| *`?\[[A-Za-z ().-]+\]\`? *\|.*$", re.M)

INDEX_ROW = re.compile(r"^\|\s*FG(\d{3})\s*\|\s*([^|]+?)\s*\|\s*\[([^\]]+)\]\(([^)]+)\.md\)",
                       re.M)


def guide_rows():
    """[(fg, label, abspath)] from EQUIPMENT-INDEX.md, in index order."""
    text = open(os.path.join(DOCS, "EQUIPMENT-INDEX.md"), encoding="utf-8").read()
    rows = []
    for m in INDEX_ROW.finditer(text):
        fg = int(m.group(1))
        link = m.group(4)
        label = m.group(3).strip()
        path = os.path.normpath(os.path.join(DOCS, link + ".md"))
        rows.append((fg, label, path))
    return rows


def discover_guides():
    """Every guide file under docs/<dir>/ with an FG row; warns on orphans."""
    on_disk = set()
    for root, _dirs, files in os.walk(DOCS):
        if root == DOCS:
            continue
        for fn in files:
            if fn.endswith(".md") and fn != "README.md" and not fn.startswith("_"):
                on_disk.add(os.path.normpath(os.path.join(root, fn)))
    indexed = {p: (fg, label) for fg, label, p in guide_rows()}
    orphans = sorted(on_disk - set(indexed))
    missing = sorted(set(indexed) - on_disk)
    for p in orphans:
        sys.stderr.write("WARNING %s: guide file has no row in EQUIPMENT-INDEX.md\n"
                         % os.path.relpath(p, REPO))
    for p in missing:
        sys.stderr.write("WARNING %s: index row points at a missing file\n"
                         % os.path.relpath(p, REPO))
    return [(fg, label, p) for p, (fg, label) in indexed.items() if os.path.exists(p)]


def counts(path):
    text = open(path, encoding="utf-8").read()
    m13 = re.search(r"^## 13\. ", text, re.M)
    body = text[:m13.start()] if m13 else text
    body = LEGEND_RE.sub("", body)
    res = {m: 0 for m in MARKERS}
    for m in MARKER_RE.finditer(body):
        res[m.group(0)[1:-1]] += 1
    # Section 0 is part of the body total, but it is reported separately: a marker
    # in the preamble has no numbered section and must never be folded into #1.
    m1 = re.search(r"^## 1\. ", body, re.M)
    pre = body[:m1.start()] if m1 else body
    pre_hits = sum(1 for _ in MARKER_RE.finditer(pre))
    if pre_hits:
        sys.stderr.write("WARNING %s: %d marker(s) in the preamble (section 0)\n"
                         % (os.path.basename(path), pre_hits))
    return res


def existing_rows():
    """Existing register rows -> {lower label: (label, field-reports cell)}.

    The existing label wins: rows written before the numbering omit the FG tag
    and a rewrite must not rename them (a rename is churn, not a fix).
    """
    text = open(REGISTER, encoding="utf-8").read()
    start = text.index("| Guide |")
    end = text.index("\n\n", start)
    out = {}
    for line in text[start:end].splitlines()[2:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # The field-reports value is the LAST cell. Indexing a fixed position
        # broke when the corroborated column shifted the table from 6 to 7
        # cells: the "preserved" value was then a count, and every guide's
        # field-report figure ballooned. Read the tail cell instead.
        if len(cells) >= 6:
            out[cells[0].lower()] = (cells[0], cells[-1])
    return out


def published_reports():
    """{FG number: count of field reports naming that FG}."""
    out = {}
    frdir = os.path.join(REPO, "field-reports")
    if not os.path.isdir(frdir):
        return out
    for fn in sorted(os.listdir(frdir)):
        if not fn.endswith(".md"):
            continue
        text = open(os.path.join(frdir, fn), encoding="utf-8").read()
        for row in reversed(text.splitlines()):
            # Field reports declare their subject in front matter or a header:
            # "fg: 26" or "**Guide:** FG026". Read only the first declaration.
            m = re.search(r"^\s*(?:fg|guide_fg)\s*:\s*(\d{1,3})\b", row, re.I) \
                or re.search(r"\*\*Guide:?\*\*\s*FG(\d{3})\b", row)
            if m:
                fg = int(m.group(1))
                out[fg] = out.get(fg, 0) + 1
                break
    return out


def label_for(fg, index_label, prior, path):
    """Keep a label that already exists; pick the one that names this FG.

    Several labels can share one guide's wording, so a plain lower-case match is
    not enough: prefer a prior label carrying this FG's tag, then an exact
    index-label match, then the index label.
    """
    tag = "(fg%03d)" % fg
    for _key, (label, _fr) in prior.items():
        if tag in label.lower():
            return label
    # Same word, different punctuation: "F@st 5260CV" vs "F@st 5260CV (FG013)".
    squash = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    target = squash(index_label)
    for _key, (label, _fr) in prior.items():
        if squash(re.sub(r"\(fg\d{3}\)", "", label)) == target:
            return label
    # Last resort: every word of the existing label appears in the index label
    # ("Quantum Gateway G1100" vs "Quantum Gateway G1100" wrapped as above).
    # "Westell 9100EM" vs index "9100EM": manufacturer words only. Accept a
    # prior label whose tokens are all present in the file name as well.
    haystack = index_label.lower() + " " + os.path.basename(os.path.dirname(path))
    haystack += " " + re.sub(r"\.md$", "", os.path.basename(path))
    tokens = set(re.findall(r"[a-z0-9]+", haystack))
    for _k, (lbl, _f) in prior.items():
        cand = re.findall(r"[a-z0-9]+", lbl.lower())
        if cand and all(w in tokens for w in cand):
            return lbl
    return index_label


def field_reports_for(fg, label, prior, published):
    old = prior.get(label.lower())
    if old is not None:
        return old[1]
    n = published.get(fg)
    return str(n) if n is not None else "0"


def main():
    guides = discover_guides()
    prior = existing_rows()
    published = published_reports()
    rows = []
    for fg, index_label, path in guides:
        label = label_for(fg, index_label, prior, path)
        c = counts(path)
        rows.append((label, "%d | %d | %d | %d | %d" % (
            c["Manufacturer-confirmed"], c["Field-verified"],
            c["Independently corroborated"], c["Community-reported"],
            c["Unresolved"]),
            field_reports_for(fg, label, prior, published)))
    text = open(REGISTER, encoding="utf-8").read()
    start = text.index("| Guide |")
    end = text.index("\n\n", start)
    old_table = text[start:end]
    # The row count is read from the existing table's first cell column only, so
    # a column added by this same rewrite (the corroborated column) does not make
    # every row look malformed and abort the shrink check.
    old_rows = 0
    for idx, line in enumerate(old_table.splitlines()):
        if idx < 2:
            continue
        if not line.strip().startswith("|"):
            break
        old_rows += 1
    body = "\n".join("| %s | %s | %s |" % (label, rest, fr)
                      for label, rest, fr in rows)
    table = ("| Guide | Manufacturer-confirmed | Field-verified | Independently corroborated | "
             "Community-reported | Unresolved | Field reports |\n"
             "|---|---|---|---|---|---|---|\n" + body)

    if len(rows) < old_rows:
        sys.stderr.write("REFUSING: %d rows would replace %d; coverage must not shrink.\n"
                         % (len(rows), old_rows))
        return 2
    old_labels = {line.strip().strip("|").split("|")[0].strip().lower()
                  for line in old_table.splitlines()[2:]}
    new_labels = {label.lower() for label, _rest, _fr in rows}
    lost = sorted(old_labels - new_labels)
    gained = sorted(new_labels - old_labels)
    if lost:
        sys.stderr.write("REFUSING: guides would lose their register row: %s\n"
                         % ", ".join(lost))
        return 2

    # Safe write: write a sibling temp file, assert the size, then os.replace.
    tmp = REGISTER + ".tmp"
    new_text = text[:start] + table + text[end:]
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(new_text)
    written = os.path.getsize(tmp)
    if written < len(old_table.encode("utf-8")) * 0.5:
        os.unlink(tmp)
        sys.stderr.write("REFUSING: output is implausibly small (%d bytes).\n" % written)
        return 2
    os.replace(tmp, REGISTER)
    print("%d rows -> %d rows" % (old_rows, len(rows)))
    print(table)
    return 0


if __name__ == "__main__":
    sys.exit(main())
