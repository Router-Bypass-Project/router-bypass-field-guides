#!/usr/bin/env python3
"""repo_model.py -- the single source of derived repository facts.

WHY: two tools measured the same things differently. check_consistency.py read
the field reports by their `Related guide` Markdown link; rewrite_register.py
looked for `**Guide:** FGnnn` / `fg:` markers that do not exist in any real
report, so the generator measured ZERO reports while the validator measured
two. The generator also preserved whatever field-report value was already in
the register, so a wrong number survived regeneration.

This module is the ONE implementation of:

  * the equipment index (docs/EQUIPMENT-INDEX.md) -> {docs-relative path: FG}
  * guide discovery (every guide file under docs/<dir>/)
  * field-report -> guide association, keyed on the report's `Related guide`
    link to ../docs/<path>.md, resolved through the index to an FG number,
    DEDUPLICATED per report (one report linking the same guide twice counts
    the guide once for that report)
  * the two distinct counts:
      total_reports  - number of field-report files (TOTAL FIELD REPORTS)
      covered_guides - number of DISTINCT FGs with at least one report
                       (DISTINCT GUIDES COVERED)
    Every count that means "guides with a documented installation" must use
    covered_guides. Two reports for one guide do not change how many guides
    are covered.

Nothing here writes files. It is imported by tools/rewrite_register.py (the
generator) and tools/check_consistency.py (the validator) so the two cannot
disagree about a number.

Classification markers are also measured here, so the generator's register
columns and the validator's recomputation use one measurement.
"""
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")
FIELD_REPORTS = os.path.join(REPO, "field-reports")
INDEX = os.path.join(DOCS, "EQUIPMENT-INDEX.md")
REGISTER = os.path.join(DOCS, "UNRESOLVED-REGISTER.md")

MARKERS = ["Manufacturer-confirmed", "Field-verified", "Independently corroborated",
           "Community-reported", "Unresolved"]
MARKER_RE = re.compile(r"\[(?:" + "|".join(re.escape(m) for m in MARKERS) + r")\]")
LEGEND_RE = re.compile(r"^\| *`?\[[A-Za-z ().-]+\]`? *\|.*$", re.M)

# The only numbering rows: "| FGnnn | ... | [label](path.md) | ...". Sub-model
# rows (FGnnna) are deliberately excluded: they are not numbered guides and
# have no register row of their own.
INDEX_NUMBERED = re.compile(r"^\|\s*FG(\d{3})\s*\|\s*([^|]+?)\s*\|\s*\[([^\]]+)\]\(([^)]+)\.md\)",
                            re.M)
INDEX_FG_CELL = re.compile(r"^\|\s*FG(\d{3}a?)\s*\|", re.M)
# A `Related guide` link inside a field report: ../docs/<path>.md
REPORT_LINK = re.compile(r"\]\(\.\./docs/([^)]+\.md)\)")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def norm_path(p):
    return os.path.normpath(p).replace(os.sep, "/")


def index_map():
    """{docs-relative path ('verizon-fios/g1100.md'): FG number}.

    Read from the EQUIPMENT-INDEX.md numbered rows only.
    """
    mapping = {}
    for m in INDEX_NUMBERED.finditer(read(INDEX)):
        fg = int(m.group(1))
        link = norm_path(m.group(4) + ".md")
        mapping.setdefault(link, fg)
    return mapping


def index_labels():
    """{FG number: index label} for numbered rows (the canonical label)."""
    out = {}
    for m in INDEX_NUMBERED.finditer(read(INDEX)):
        out.setdefault(int(m.group(1)), m.group(3).strip())
    return out


def indexed_fg_tokens():
    """Every FG cell in the index, including sub-model rows (FGnnna)."""
    return {m.group(1) for m in INDEX_FG_CELL.finditer(read(INDEX))}


def guide_files():
    """Every guide file under docs/<dir>/ (not README, not _TEMPLATE, not the
    two top-level index files). Sorted."""
    out = []
    for root, _dirs, files in os.walk(DOCS):
        if root == DOCS:
            continue
        for fn in files:
            if not fn.endswith(".md"):
                continue
            if fn == "README.md" or fn.startswith("_"):
                continue
            out.append(os.path.join(root, fn))
    return sorted(out)


def guide_relpath(path):
    """docs-relative posix path for a guide file."""
    return os.path.relpath(path, DOCS).replace(os.sep, "/")


def guide_h1(path):
    """First H1 text of a guide, or '' if none."""
    for line in read(path).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def norm_label(text):
    """Case- and punctuation-blind form of a register label or heading."""
    return re.sub(r"[^a-z0-9]", "", (text or "").lower())


def row_identifies(label, stem, h1, fg_tags):
    """Does a register row LABEL identify the guide with this stem/H1?

    The single rule shared by the generator (which label to keep or write) and
    the validator (which row belongs to which guide). A label identifies a
    guide when it carries an FG tag naming the guide's FG exactly, or when its
    normalised text equals the guide's filename stem or its H1 heading.

    It deliberately does NOT accept a label that merely contains, resembles or
    overlaps the guide's name: that fuzzy matching let a duplicate row under a
    different label ("Some Other UBC1338 Name (FG026)") pass as the guide's
    row. Substring matching on a 3-digit tag would also make "(FG001)" match
    FG0010-style text, so tags are compared exactly.
    """
    tags = {("fg%03d" % int(t)) for t in re.findall(r"\(fg(\d{3})\)", (label or "").lower())}
    if tags:
        return tags == {("fg%03d" % fg_tags)}
    n = norm_label(label)
    return bool(n) and n in {norm_label(stem), norm_label(h1)} - {""}


def counts(path):
    """{'Manufacturer-confirmed': n, ...} markers in the guide body.

    The body is everything before section 13; the classification legend table
    itself is excluded.
    """
    text = read(path)
    m13 = re.search(r"^## 13\. ", text, re.M)
    body = text[:m13.start()] if m13 else text
    body = LEGEND_RE.sub("", body)
    res = {m: 0 for m in MARKERS}
    for m in MARKER_RE.finditer(body):
        res[m.group(0)[1:-1]] += 1
    return res


def preamble_marker_count(path):
    """Markers before section 1 (i.e. in the unnumbered preamble)."""
    text = read(path)
    m13 = re.search(r"^## 13\. ", text, re.M)
    body = text[:m13.start()] if m13 else text
    body = LEGEND_RE.sub("", body)
    m1 = re.search(r"^## 1\. ", body, re.M)
    pre = body[:m1.start()] if m1 else body
    return sum(1 for _ in MARKER_RE.finditer(pre))


def report_files():
    """Every published field-report file (README.md excluded). Sorted."""
    if not os.path.isdir(FIELD_REPORTS):
        return []
    return [os.path.join(FIELD_REPORTS, fn)
            for fn in sorted(os.listdir(FIELD_REPORTS))
            if fn.endswith(".md") and fn != "README.md"]


def report_guides(path, mapping):
    """The distinct FG numbers one report documents.

    Association is the `Related guide` link to ../docs/<path>.md, resolved
    through the equipment index. Repeated links inside one report count once.
    """
    seen = set()
    for link in REPORT_LINK.findall(read(path)):
        fg = mapping.get(norm_path(link))
        if fg is not None:
            seen.add(fg)
    return seen


def field_reports(mapping=None):
    """Measure the field reports once, for both counts.

    Returns a dict:
      total_reports  int                      - number of report files
      by_fg          {FG: number of reports} - one increment per report that
                                               documents that FG
      covered_guides int                      - len(by_fg); the number of
                                               DISTINCT guides with >=1 report
      unresolved     [(report filename, [links])] - links that matched no
                                               numbered guide
    """
    if mapping is None:
        mapping = index_map()
    by_fg = {}
    unresolved = []
    files = report_files()
    for path in files:
        fgs = report_guides(path, mapping)
        for fg in fgs:
            by_fg[fg] = by_fg.get(fg, 0) + 1
        if not fgs:
            links = [norm_path(x) for x in REPORT_LINK.findall(read(path))]
            unresolved.append((os.path.basename(path), links))
    return {
        "total_reports": len(files),
        "by_fg": by_fg,
        "covered_guides": len(by_fg),
        "unresolved": unresolved,
    }
