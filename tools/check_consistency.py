#!/usr/bin/env python3
"""
check_consistency.py - cross-file prose and table consistency checks.

WHY: the three original validators read section 13 markers, headings and links.
They do not read the sentences around them. Every version/count defect found in
the 2026-12-11 public audit (stale v0.1 banners, "twenty-six" / "25 of 25" /
"All 27", malformed table rows that render shifted, a guide missing from the
register, a released version with no CHANGELOG section) passed them clean.
This script covers exactly that class of defect. It makes no content judgement.

CHECKS
  C1  markdown table rows have the same cell count as their header, in every
      tracked .md file (fenced code blocks are skipped)
  C2  the newest released CHANGELOG section matches the newest version tag
  C3  no version banner ("**v0.N - ...**") is older than the newest release
  C4  prose guide-count claims ("N of M guides", "All N guides",
      "Twenty-five ... guides", "Converted (N of M)") agree with the number of
      numbered rows in docs/EQUIPMENT-INDEX.md
  C5  every guide file under docs/*/ has a row in docs/UNRESOLVED-REGISTER.md
  C6  guide enumeration: index rows are FG001..FGnnn with no gaps, the number
      of guide files equals the number of rows, and every guide file is listed
  C7  no "project research / research compilation / research archive" strings
      in public files

USAGE: python3 tools/check_consistency.py [--json]
EXIT:  0 clean, 1 problems
"""
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BANNER_RE = re.compile(r"^\*\*v?(\d+\.\d+(?:\.\d+)?)\s*[-\u2014]", re.M)
CHANGELOG_HDR = re.compile(r"^## \[(\d+\.\d+(?:\.\d+)?)\] - (\d{4}-\d{2}-\d{2})$", re.M)
INDEX_ROW = re.compile(r"^\|\s*FG(\d{3})\s*\|", re.M)

NUMBER_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "twenty-one": 21, "twenty-two": 22, "twenty-three": 23,
    "twenty-four": 24, "twenty-five": 25, "twenty-six": 26,
    "twenty-seven": 27, "twenty-eight": 28, "twenty-nine": 29, "thirty": 30,
}
_W = r"(twenty(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?)"
COUNT_SENTENCE_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:numbered\s+)?guides\s+"
    r"(?:are|is|have|has)\s+(?:been\s+)?(?P<verb>converted|published)\b", re.I)
CONVERTED_RE = re.compile(
    r"\b(?P<n>\d+)\s+(?:of\s+the\s+\d+\s+numbered\s+)?guides?\b"
    r"(?=[^.\n]{0,40}?\bconverted\b)", re.I)
# A bare "the other 25 guides" / "25 guides have no" is checked separately.
REMAINDER_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:of\s+the\s+(?P<m>\d+)\s+)?"
    r"(?:numbered\s+)?guides?\b(?=\s+(?:have|has)\s+no\b)", re.I)
PROSE_GUIDES_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:numbered\s+)?guides\b", re.I)
ALL_COUNT_RE = re.compile(
    r"\bAll\s+(?P<n>\d+)\s+(?:of\s+the\s+\d+\s+)?(?:numbered\s+)?"
    r"(?:source\s+|equipment\s+field\s+)?guides?\b", re.I)
# "Twenty-five guides remain untested": a number word bound to a sentence about
# the guides that are NOT covered by a documented installation.
UNCOVERED_RE = re.compile(
    r"(?P<w>" + _W + r")\s+(?:numbered\s+)?guides?\s+"
    r"(?:remain\s+(?:untested|uncovered)|have\s+no\s+(?:firsthand\s+)?evidence)", re.I)
STATUS_LINE_RE = re.compile(
    r"^\s*-\s+\*\*(?P<label>Converted|Not converted|Published)\s+"
    r"(?:\((?P<a>\d+) of (?P<b>\d+)\)|\((?P<a2>\d+)\))\.?\*\*")
STATUS_WANT = {"Converted": None, "Not converted": 0, "Published": None}  # None: derived  # None: total-offset
# Only these files may state a guide count; others legitimately say "two guides".
COUNT_SCOPED = {"README.md", "docs/EQUIPMENT-INDEX.md",
                "docs/verizon-fios/README.md", "docs/optimum-cablevision/README.md"}

PRIVATE_STRINGS = ["project research", "research compilation", "research archive",
                  "source research"]


def rel(p):
    return os.path.relpath(p, REPO)


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def tracked_md():
    out = set()
    for args in (["git", "ls-files", "-z"],
                 ["git", "ls-files", "-z", "--others", "--exclude-standard"]):
        try:
            raw = subprocess.run(args, cwd=REPO, capture_output=True,
                                 check=False).stdout
        except OSError:
            raw = b""
        for name in raw.split(b"\x00"):
            if not name:
                continue
            p = os.path.join(REPO, name.decode("utf-8", "surrogateescape"))
            if p.endswith(".md") and os.path.isfile(p):
                out.add(p)
    return sorted(out)


def guide_files():
    docs = os.path.join(REPO, "docs")
    out = []
    for root, _dirs, files in os.walk(docs):
        if root == docs:
            continue  # EQUIPMENT-INDEX / UNRESOLVED-REGISTER are not guides
        for fn in files:
            if not fn.endswith(".md"):
                continue
            if fn == "README.md" or fn.startswith("_"):
                continue
            out.append(os.path.join(root, fn))
    return sorted(out)


def index_map():
    """relative path under docs/ -> FG number, read from EQUIPMENT-INDEX.md."""
    text = read(os.path.join(REPO, "docs", "EQUIPMENT-INDEX.md"))
    mapping = {}
    for line in text.splitlines():
        m = re.match(r"^\|\s*FG(\d{3})\s*\|", line)
        if not m:
            continue
        link = re.search(r"\]\(([^)]+\.md)\)", line)
        if link:
            mapping[link.group(1)] = int(m.group(1))
    return mapping


def release_tags():
    """Release tags from the PUBLIC repository, not just this checkout.

    A local `git tag --list` is wrong for this check: tags are created on the
    remote, and a fresh or shallow clone has none. Reading only local tags made
    the banner/release check silently inert (it reported 'newest release v0.1'
    while v0.2 was already published). We therefore union local and remote refs
    and FAIL EXPLICITLY when neither can be read, rather than skipping.
    """
    raws = []
    for argv in (["git", "tag", "--list"],
                 ["git", "ls-remote", "--tags", "--refs", "origin"]):
        try:
            res = subprocess.run(argv, cwd=REPO, capture_output=True, check=False)
            if res.returncode == 0:
                raws.append(res.stdout.decode())
        except OSError:
            pass
    if not raws:
        raise SystemExit("FATAL: cannot read release tags (git tag / git ls-remote "
                         "both failed). Refusing to pass a version check that "
                         "could not be evaluated.")
    blob = chr(10).join(raws)
    tags = {m.group(0) for m in re.finditer(r"v\d+\.\d+(?:\.\d+)?$", blob, re.M)}
    tags |= {m.group(1) for m in re.finditer(r"refs/tags/(v\d+\.\d+(?:\.\d+)?)$", blob, re.M)}
    if not tags:
        raise SystemExit("FATAL: git responded but returned no vN.N release tags. "
                         "Refusing to pass a version check that could not be "
                         "evaluated.")
    return sorted(tags, key=lambda s: tuple(int(x) for x in s[1:].split(".")))


def vtuple(s):
    parts = [int(x) for x in s.split(".")]
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts)


# --------------------------------------------------------------- table parsing
def split_row(line):
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    cells, cur, i = [], [], 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            cur.append("\\|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur))
    return cells


DELIM_RE = re.compile(r"^\|?[\s:|-]+\|[\s:|-]*$")


def tables(text):
    """Yield (header_line_no, header_cells, [(line_no, cells), ...])."""
    lines = text.splitlines()
    out, i, in_fence = [], 0, False
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        if line.strip().startswith("|") and i + 1 < len(lines):
            delim = lines[i + 1].strip()
            if DELIM_RE.match(delim) and "-" in delim:
                rows, j = [], i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    rows.append((j + 1, split_row(lines[j])))
                    j += 1
                out.append((i + 1, split_row(line), rows))
                i = j
                continue
        i += 1
    return out


def table_cell_counts(text):
    bad = []
    for _hdr, header, rows in tables(text):
        want = len(header)
        for lineno, cells in rows:
            if len(cells) != want:
                bad.append((lineno, want, len(cells)))
    return bad


# -------------------------------------------------------------------- checks
def check_tables(files, problems):
    for p in files:
        for lineno, want, got in table_cell_counts(read(p)):
            problems.append("%s:%d: table row has %d cells, header has %d"
                            % (rel(p), lineno, got, want))


def check_changelog(problems, warnings):
    text = read(os.path.join(REPO, "CHANGELOG.md"))
    sections = {m.group(1): m.group(2) for m in CHANGELOG_HDR.finditer(text)}
    tags = release_tags()
    if not tags:
        problems.append("CHANGELOG.md: no release tags could be read; the release "
                        "check cannot be evaluated and must not pass silently")
        return
    newest = tags[-1][1:]
    if newest not in sections:
        problems.append("CHANGELOG.md: no '## [%s] - YYYY-MM-DD' dated section; "
                        "newest tag is v%s (sections: %s)"
                        % (newest, newest, sorted(sections) or "none"))
        return
    shipped = max(sections, key=vtuple)
    if vtuple(shipped) < vtuple(newest):
        problems.append("CHANGELOG.md: newest dated section %s is older than v%s"
                        % (shipped, newest))
    m = re.search(r"^## \[Unreleased\][^\n]*\n(.*?)(?=^## \[)", text, re.S | re.M)
    if m and re.search(r"^####\s+(Added|Changed|Fixed|Removed)", m.group(1), re.M) \
            and re.search(r"^- \S", m.group(1), re.M):
        warnings.append("CHANGELOG.md: [Unreleased] still lists entries while v%s "
                        "is released" % newest)


def check_banners(files, problems):
    tags = release_tags()
    if not tags:
        return
    want = vtuple(tags[-1][1:])
    for p in files:
        text = read(p)
        for m in BANNER_RE.finditer(text):
            if vtuple(m.group(1)) < want:
                lineno = text[:m.start()].count("\n") + 1
                problems.append("%s:%d: banner says v%s, newest release is v%s"
                                % (rel(p), lineno, m.group(1), tags[-1][1:]))


def _num(m):
    if m.group("w"):
        word = m.group("w").lower().replace(" ", "-")
        return NUMBER_WORDS.get(word)
    return int(m.group("n"))


def check_prose_counts(total, reported, problems):
    if not total:
        return
    for p in tracked_md():
        name = rel(p).replace(os.sep, "/")
        # A sandbox copy may sit outside this repo, so compare without a prefix.
        if not any(name == s or name.endswith("/" + s) for s in COUNT_SCOPED):
            continue

        text = read(p)
        for lineno, line in enumerate(text.splitlines(), 1):
            if re.match(r"^\s*\|", line):
                continue  # tables are checked structurally by C1/C6
            # Blockquote banners ("    > ...") count too: the stale-count banner
            # was a blockquote and passed the first version of this check.
            if not line.strip():
                continue
            line = re.sub(r"^\s*(?:>\s*)+", "", line)
            skip_spans = []
            m = STATUS_LINE_RE.match(line)
            if m:
                if m.group("a") is None and m.group("label") == "Published":
                    # "Published (N)." form: a bare count, no "of total".
                    only = int(m.group("a2"))
                    if only != reported:
                        problems.append(
                            "%s:%d: '%s (%d)' but %d guides have a published installation"
                            % (name, lineno, m.group("label"), only, reported))
                    continue
                if m.group("a") is None:
                    continue
                a, b = int(m.group("a")), int(m.group("b"))
                # "Converted" and "Published" are derived, not fixed numbers:
                # converted = total - published, published = number of reports.
                want = STATUS_WANT[m.group("label")]
                if want is None:
                    want = (total - reported
                            if m.group("label") == "Converted" else reported)
                if b != total:
                    problems.append("%s:%d: '%s (%d of %d)' but the index lists %d"
                                    % (name, lineno, m.group("label"), a, b, total))
                elif want is not None and a != want:
                    problems.append("%s:%d: '%s (%d of %d)' but %d guides are %s"
                                    % (name, lineno, m.group("label"), a, b, want,
                                       m.group("label").lower()))
                continue
            for m in UNCOVERED_RE.finditer(line):
                n = NUMBER_WORDS.get(m.group("w").lower().replace(" ", "-"))
                # A documented installation exists for 2 guides; a claim that
                # only N guides are covered is only correct when N == total.
                if n is not None and n != total:
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation" % (name, lineno, m.group(0), total - reported))
                skip_spans.append(m.span())
            for m in ALL_COUNT_RE.finditer(line):
                n = int(m.group("n"))
                if n != total:
                    problems.append("%s:%d: '%s' but the index lists %d"
                                    % (name, lineno, m.group(0), total))
            for m in REMAINDER_RE.finditer(line):
                n = _num(m)
                if m.group("m") is not None and int(m.group("m")) != total:
                    problems.append("%s:%d: '%s' but the index lists %d guides"
                                    % (name, lineno, m.group(0), total))
                elif n is not None and n != total - reported:
                    problems.append("%s:%d: '%s' but the index lists %d guides "
                                    "(%d published from field reports)"
                                    % (name, lineno, m.group(0), total, 2))
            for m in COUNT_SENTENCE_RE.finditer(line):
                n = _num(m)
                want = total - reported if m.group("verb").lower() == "converted" else reported
                if n is not None and n != want:
                    problems.append("%s:%d: '%s' but %d guides are %s "
                                    "according to the index"
                                    % (name, lineno, m.group(0), want,
                                       m.group("verb").lower()))
            for m in CONVERTED_RE.finditer(line):
                n = int(m.group("n"))
                if n != total - reported:
                    problems.append("%s:%d: '%d ... converted' but %d guides are "
                                    "converted in the index"
                                    % (name, lineno, n, total - reported))
                skip_spans.append(m.span())
            for m in PROSE_GUIDES_RE.finditer(line):
                n = _num(m)
                # An overlap with a claim already checked at a different
                # expected value ("N ... converted" -> total - reported, "N guides
                # remain untested" -> total - reported) is skipped here.
                if any(s <= m.start() < e for s, e in skip_spans):
                    continue
                if n is not None and n != total:
                    problems.append("%s:%d: '%s' but the index lists %d guides"
                                    % (name, lineno, m.group(0), total))


def guide_h1(path):
    """First H1 text of a guide, lower-cased and stripped, or '' if none."""
    for line in read(path).splitlines():
        if line.startswith("# "):
            return line[2:].strip().lower()
    return ""


def check_register(guides, mapping, problems):
    text = read(os.path.join(REPO, "docs", "UNRESOLVED-REGISTER.md"))
    rowset = set()
    for line in text.splitlines():
        m = re.match(r"^\|\s*([^|]+?)\s*\|", line)
        if m and m.group(1) != "Guide" and not m.group(1).startswith("---"):
            rowset.add(m.group(1).lower())
    # Matching rule: a guide file is covered when some register row names it,
    # either by its "FGnnn" tag (rows written since the numbering), or by its
    # filename stem (rows written before it), or by the guide's own H1 text.
    # The order number is NOT used: it drifts, which is the defect being caught.
    stems = {}
    for row in rowset:
        stems[re.sub(r"[^a-z0-9]", "", row)] = True
    for g in guides:
        relpath = os.path.relpath(g, os.path.join(REPO, "docs")).replace("\\", "/")
        fg = mapping.get(relpath)
        stem = re.sub(r"[^a-z0-9]", "", os.path.splitext(os.path.basename(g))[0])
        h1 = guide_h1(g)
        by_fg = fg is not None and any("(fg%03d)" % fg in row for row in rowset)
        by_key = stem in stems
        by_h1 = bool(h1) and re.sub(r"[^a-z0-9]", "", h1) in stems
        if not (by_fg or by_key or by_h1):
            problems.append("docs/UNRESOLVED-REGISTER.md: no row for %s%s"
                            % (rel(g), " (FG%03d)" % fg if fg else ""))
    # Presence alone is not enough. A regenerated register can be present and
    # still carry a stale count for one guide (this happened: G3100 stayed at 17
    # after its markers were edited to 16, and every check passed). Recompute
    # each guide's markers from its own body and compare to the register row.
    def _norm(x):
        return re.sub(r"[^a-z0-9]", "", (x or "").lower())

    def _measured(path):
        text_body = read(path)
        m13 = re.search(r"^## 13\. ", text_body, re.M)
        body = text_body[:m13.start()] if m13 else text_body
        body = re.sub(r"^\| *`?\[[A-Za-z ().-]+\]`? *\|.*$", "", body, flags=re.M)
        names = ["Manufacturer-confirmed", "Field-verified",
                 "Independently corroborated", "Community-reported", "Unresolved"]
        # Drop the Corroborated position so the tuple lines up with the row.
        full = [body.count("[%s]" % m) for m in names]
        return (full[0], full[1], full[3], full[4])

    reg_counts = {}
    for line in text.splitlines():
        cells = [c.strip() for c in split_row(line)]
        if len(cells) < 5:
            continue
        if not all(re.fullmatch(r"-?\d+", c) for c in cells[1:5]):
            continue
        # Register rows carry four numeric columns: Manufacturer, Field,
        # Community, Unresolved. "Independently corroborated" is not shown.
        reg_counts[_norm(cells[0])] = tuple(int(c) for c in cells[1:5])

    for g in guides:
        relpath = os.path.relpath(g, os.path.join(REPO, "docs")).replace("\\", "/")
        fg = mapping.get(relpath)
        # Match a register row to this guide by ANY of: the FG tag appearing
        # anywhere in the row label (rows are written "Name (FG012)"), the
        # filename stem, or the guide H1 - all whitespace/punctuation normalised.
        # Substring matching on the FG tag is essential: exact-normalising the
        # whole label produced "tm3402fg012", which matched no candidate and
        # silently skipped 19 of 27 guides.
        fg_token = _norm("FG%03d" % fg) if fg is not None else None
        stem = _norm(os.path.splitext(os.path.basename(g))[0])
        h1n = _norm(guide_h1(g))
        hit = None
        for rowkey in reg_counts:
            if fg_token and fg_token in rowkey:
                hit = rowkey
                break
            if rowkey == stem or (h1n and rowkey == h1n):
                hit = rowkey
                break
        if hit is None:
            continue

        actual = _measured(g)
        if actual != reg_counts[hit]:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' says %s but the guide "
                "body measures %s (Manufacturer, Field, Corroborated, "
                "Community, Unresolved)" % (hit, reg_counts[hit], actual))



def check_enumeration(guides, mapping, problems):
    fgs = sorted(mapping.values())
    if not fgs:
        return
    total = len(fgs)
    missing = sorted(set(range(1, total + 1)) - set(fgs))
    dupes = sorted({x for x in fgs if fgs.count(x) > 1})
    if missing or dupes:
        problems.append("docs/EQUIPMENT-INDEX.md: FG numbers are not 1..%d "
                        "(missing %s, duplicate %s)" % (total, missing, dupes))
    if len(guides) != total:
        problems.append("guide enumeration: %d guide files but %d index rows"
                        % (len(guides), total))
    for g in guides:
        relpath = os.path.relpath(g, os.path.join(REPO, "docs")).replace("\\", "/")
        if relpath not in mapping:
            problems.append("%s: not listed in docs/EQUIPMENT-INDEX.md" % rel(g))


def check_private(files, problems):
    for p in files:
        text = read(p)
        # Scan a whitespace-collapsed copy as well as the raw text. A phrase
        # wrapped across a line break ("The source\n    research") is invisible
        # to a plain substring search but still reads as the phrase to a human.
        collapsed = re.sub(r"\s+", " ", text).lower()
        low = text.lower()
        for s in PRIVATE_STRINGS:
            needle = re.sub(r"\s+", " ", s).lower()
            seen = set()
            start = low.find(s)
            while start != -1:
                lineno = text[:start].count("\n") + 1
                problems.append("%s:%d: public file references '%s'"
                                % (rel(p), lineno, text[start:start + len(s)]))
                start = low.find(s, start + 1)
            cstart = collapsed.find(needle)
            while cstart != -1:
                # Report the wrapped case even though the raw scan missed it.
                problems.append(
                    "%s: public file contains '%s' split across a line break"
                    % (rel(p), needle))
                break

def main():
    problems, warnings = [], []
    files = tracked_md()
    guides = guide_files()
    mapping = index_map()
    total = len(mapping)
    # Number of guides with a documented installation == number of published reports.
    # Derived, never hard-coded: add a report and the expected counts move with it.
    reported = len([f for f in os.listdir(os.path.join(REPO, "field-reports"))
                    if f.endswith(".md") and f != "README.md"])

    check_tables(files, problems)
    check_changelog(problems, warnings)
    check_banners(files, problems)
    check_prose_counts(total, reported, problems)
    check_register(guides, mapping, problems)
    check_enumeration(guides, mapping, problems)
    # The regression suite plants defects inside a copy of the tree; its
    # fixture text is not part of the published corpus.
    check_private([p for p in files
                   if rel(p).replace(os.sep, "/") != "tools/test_validators.py"],
                  problems)

    if "--json" in sys.argv:
        print(json.dumps({"problems": problems, "warnings": warnings}, indent=2))
    else:
        for w in warnings:
            print("WARN " + w)
        for p in problems:
            print("FAIL " + p)
        if not problems:
            tags = release_tags()
            print("Consistency checks clean: %d markdown files, %d guides in the "
                  "index, %d guide files, newest release %s."
                  % (len(files), total, len(guides), tags[-1] if tags else "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
