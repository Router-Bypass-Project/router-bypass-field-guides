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
  C5  exactly ONE register row per numbered FG: every guide file has a row,
      a row naming an FG the index does not define is an orphan, a row whose
      label cannot be resolved to exactly one guide is ambiguous, and two rows
      for the same guide under DIFFERENT labels are rejected (a 1:1 bijection
      between guide files and register rows)
  C6  guide enumeration: index rows are FG001..FGnnn with no gaps, the number
      of guide files equals the number of rows, and every guide file is listed
  C7  no "project research / research compilation / research archive" strings
      in public files
  C8  the register has the COMPLETE schema: the five evidence-classification
      columns AND the field-report count column, in order. A missing column
      fails with a message naming it.
  C9  field-report counts are DISTINCT-GUIDE counts, not report counts: the
      register's Field reports column is the number of reports naming that
      guide, and prose counts of guides with a documented installation use
      covered_guides (distinct FGs), never total_reports

All measurements shared with tools/rewrite_register.py come from
tools/repo_model.py, so the generator and the validator cannot disagree.

USAGE: python3 tools/check_consistency.py [--json]
EXIT:  0 clean, 1 problems
"""
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repo_model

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
# "... guides have no documented installation": a remainder claim, checked
# against total - reported by the REMAINDER pass. The uncovered pass owns the
# "... remain untested" and "... have no firsthand evidence" phrasing.
DOC_ABSENT_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:of\s+the\s+(?P<m>\d+)\s+)?"
    r"(?:numbered\s+)?guides?\b(?=[^.\n]{0,40}\b(?:have|has)\s+no\s+documented)", re.I)
# "N guides have no ..." - an uncovered-count claim. The verb may be separated
# from "guides" by a qualifying clause ("guides remain untested and have no"),
# so a bounded non-newline span is allowed before have/has.
REMAINDER_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:of\s+the\s+(?P<m>\d+)\s+)?"
    r"(?:numbered\s+)?guides?\b"
    r"(?=[^.\n]{0,40}(?:does\s+not|do\s+not|have\s+no\s+(?!(?:documented|firsthand))"
    r"|has\s+no\s+(?!(?:documented|firsthand)))\b)", re.I)
PROSE_GUIDES_RE = re.compile(
    r"(?:(?P<w>" + _W + r")|\b(?P<n>\d+))\s+(?:numbered\s+)?guides\b", re.I)
ALL_COUNT_RE = re.compile(
    r"\bAll\s+(?P<n>\d+)\s+(?:of\s+the\s+\d+\s+)?(?:numbered\s+)?"
    r"(?:source\s+|equipment\s+field\s+)?guides?\b", re.I)
# "Twenty-five guides remain untested": a number word bound to a sentence about
# the guides that are NOT covered by a documented installation.

UNCOVERED_RE = re.compile(
    r"(?P<w>" + _W + r")\s+(?:numbered\s+)?guides?\b"
    r"(?=[^.\n]{0,40}(?:remain|have|has))"
    r"[^.\n]{0,40}?(?:remain\s+(?:untested|uncovered)"
    r"|(?:have|has)\s+no\s+(?:firsthand\s+)?evidence)", re.I)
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


def release_tags(warnings=None):
    """Release tags from the PUBLIC repository, not just this checkout.

    A local `git tag --list` is wrong for this check: tags are created on the
    remote, and a fresh or shallow clone has none. Reading only local tags made
    the banner/release check silently inert (it reported 'newest release v0.1'
    while v0.2 was already published). We therefore union local and remote refs
    and FAIL EXPLICITLY when neither can be read, rather than skipping.

    A FAILED remote read is not treated as "use local tags": a stale local
    checkout can hold older tags than the remote and would then pass a version
    check it should not. If ls-remote fails:
      * with no local tags at all -> FATAL (nothing to evaluate)
      * with only local tags     -> an explicit problem is appended and an
                                   explicit warning names LOCAL-only verification
    The offline case is therefore loud, never silent. Returns (tags, source)
    where source is 'remote' or 'local-only'.
    """
    def _run(argv):
        try:
            res = subprocess.run(argv, cwd=REPO, capture_output=True, check=False)
        except OSError as exc:
            return None, "cannot execute %s: %s" % (" ".join(argv), exc)
        if res.returncode != 0:
            return None, ("%s exited %d: %s"
                          % (" ".join(argv), res.returncode,
                             res.stderr.decode("utf-8", "replace").strip()[:200]))
        return res.stdout.decode("utf-8", "replace"), None

    local_raw, _local_err = _run(["git", "tag", "--list"])
    remote_raw, remote_err = _run(["git", "ls-remote", "--tags", "--refs", "origin"])

    def _tagset(text):
        s = {m.group(0) for m in re.finditer(r"v\d+\.\d+(?:\.\d+)?$", text or "", re.M)}
        s |= {m.group(1) for m in re.finditer(r"refs/tags/(v\d+\.\d+(?:\.\d+)?)$",
                                              text or "", re.M)}
        return s

    local_tags = _tagset(local_raw)
    if remote_err is not None:
        # The remote could not be read. Never silently prefer local tags.
        if not local_tags:
            raise SystemExit(
                "FATAL: cannot read release tags (git tag and git ls-remote both "
                "failed; ls-remote: %s). Refusing to pass a version check that "
                "could not be evaluated." % remote_err)
        msg = ("release-tag check: git ls-remote FAILED (%s) and only LOCAL tags "
               "were available %s. A stale checkout can hold older tags than the "
               "remote, so the version check cannot be trusted - re-run with "
               "network access." % (remote_err, sorted(local_tags)))
        if warnings is not None:
            warnings.append(msg)
        tags = sorted(local_tags,
                      key=lambda s: tuple(int(x) for x in s[1:].split(".")))
        return tags, "local-only"

    blob = chr(10).join(t for t in (remote_raw, local_raw) if t)
    tags = {m.group(0) for m in re.finditer(r"v\d+\.\d+(?:\.\d+)?$", blob, re.M)}
    tags |= {m.group(1) for m in re.finditer(r"refs/tags/(v\d+\.\d+(?:\.\d+)?)$", blob, re.M)}
    if not tags:
        raise SystemExit("FATAL: git responded but returned no vN.N release tags. "
                         "Refusing to pass a version check that could not be "
                         "evaluated.")
    return sorted(tags, key=lambda s: tuple(int(x) for x in s[1:].split("."))), "remote"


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
    tags, source = release_tags(warnings)
    if not tags:
        problems.append("CHANGELOG.md: no release tags could be read; the release "
                        "check cannot be evaluated and must not pass silently")
        return
    if source == "local-only":
        problems.append("CHANGELOG.md: release-tag check ran on LOCAL tags only "
                        "(git ls-remote failed); a stale checkout can pass a "
                        "version check it should not. Re-run with network access")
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
    tags, _source = release_tags()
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


def check_prose_counts(total, covered_guides, problems):
    """C4/C9: prose counts, with DISTINCT-GUIDE semantics.

    `covered_guides` is the number of DISTINCT guides that have at least one
    field report (tools/repo_model.field_reports()['covered_guides']), NOT the
    number of report files. A second report for a guide already covered adds a
    report but covers no new guide, so it must not move any expected count on
    this page. The wording below says "covered", not "reported", for exactly
    that reason.

    Two DIFFERENT claims are checked here and must not be conflated:
      * a TOTAL claim ("27 guides", "All 27 guides") - expected = total
      * an UNCOVERED claim ("25 guides have no documented installation") -
        expected = total - covered_guides
    """
    if not total:
        return
    reported = covered_guides  # distinct guides, kept for the messages below
    for p in tracked_md():
        name = rel(p).replace(os.sep, "/")
        # A sandbox copy may sit outside this repo, so compare without a prefix.
        # A sandbox copy sits outside this repo, so match on the path suffix too
        # ... but a bare top-level file ("README.md") has no leading slash, so
        # the old endswith("/README.md") never matched it and the top-level
        # README was silently exempt from every prose count check (IR-19/20).
        # name is relative to REPO (the sandbox in tests), so compare suffixes
        # of the relative path. A bare top-level file has no "/", so "README.md"
        # must also match by exact suffix against COUNT_SCOPED itself.
        if not any(name == s or name.endswith("/" + s)
                   or s == name.split("/")[-1] and "/" not in name
                   or name.endswith(s) for s in COUNT_SCOPED):
            continue

        text = read(p)
        # Count claims wrap across lines in this corpus. Evaluating one physical
        # line at a time made every wrapped claim invisible, which is how a
        # 26-of-27 claim sat on the front page unchallenged. Join each paragraph
        # (blank-line separated) into one logical line first, and report the
        # number of the line the paragraph starts on.
        paragraphs = []
        cur, start = [], None
        for idx, physical in enumerate(text.splitlines(), 1):
            if not physical.strip():
                if cur:
                    paragraphs.append((start, ' '.join(cur)))
                    cur, start = [], None
                continue
            # A list item starts a NEW logical line: consecutive bullets are not
            # blank-line separated, and joining them hid every bullet after the
            # first from the ^-anchored status checks.
            if re.match(r'^\s{0,3}(?:[-*+]|\d+[.)])\s+', physical) and cur:
                paragraphs.append((start, ' '.join(cur)))
                cur = []
            if start is None or not cur:
                start = idx
            cur.append(re.sub(r'^\s*(?:>\s*)+', '', physical).strip())
        if cur:
            paragraphs.append((start, ' '.join(cur)))

        for lineno, line in paragraphs:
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
                    if only != covered_guides:
                        problems.append(
                            "%s:%d: '%s (%d)' but %d distinct guides are covered by a "
                            "field report"
                            % (name, lineno, m.group("label"), only, covered_guides))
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
                # "N guides remain untested" is the uncovered count, i.e.
                # total minus the guides a field report COVERS.
                want = total - covered_guides
                if n is not None and n != want:
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d distinct guide(s) "
                                    "covered by a field report)"
                                    % (name, lineno, m.group(0), want, total,
                                       covered_guides))
                # Claimed at the uncovered expected value: keep the generic
                # PROSE_GUIDES pass from re-checking it against total. The span
                # runs to the end of the line (not a fixed window) so the later
                # "have no firsthand evidence" words are covered too.
                skip_spans.append((m.start(), len(line)))
            for m in DOC_ABSENT_RE.finditer(line):
                # "... guides have no documented installation": an UNCOVERED
                # claim, compared only against total - covered_guides. It is
                # never checked against the total: a total-equal figure here
                # ("27 guides have no documented installation") is exactly the
                # confusion this check exists to prevent, so it must FAIL.
                n = _num(m)
                if m.group("m") is not None and int(m.group("m")) != total:
                    problems.append("%s:%d: '%s' but the index lists %d guides"
                                    % (name, lineno, m.group(0), total))
                # The of-the-N qualifier names the TOTAL, not the uncovered figure,
                # so 27-of-27 must still be compared against total - covered.
                if n is not None and n != total - covered_guides:
                    problems.append(
                        "%s:%d: '%s' but %d guides have no documented installation "
                        "(of %d; %d distinct guide(s) covered by a field report)"
                        % (name, lineno, m.group(0), total - covered_guides,
                           total, covered_guides))
                # The pass below must not re-check this span against the total.
                skip_spans.append(m.span())
            for m in ALL_COUNT_RE.finditer(line):
                n = int(m.group("n"))
                if n != total:
                    problems.append("%s:%d: '%s' but the index lists %d"
                                    % (name, lineno, m.group(0), total))
            for m in REMAINDER_RE.finditer(line):
                # Claimed here, so the generic PROSE_GUIDES pass below must not
                # re-check the same span against the WRONG expected value (total
                # rather than total - reported). IR-19's "... have no" case is
                # exactly the one that was double-checked and mis-flagged.
                skip_spans.append(m.span())
                n = _num(m)
                if m.group("m") is not None and int(m.group("m")) != total:
                    problems.append("%s:%d: '%s' but the index lists %d guides"
                                    % (name, lineno, m.group(0), total))
                elif n is not None and n != total - covered_guides:
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d distinct guide(s) "
                                    "covered by a field report)"
                                    % (name, lineno, m.group(0), total - covered_guides,
                                       total, covered_guides))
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
                # A bare "N guides" claim may be a total OR an uncovered count:
                # accept it when it equals either, and report the derived
                # uncovered figure in the diagnostic (IR-19/IR-20).
                if any(s <= m.start() < e for s, e in skip_spans):
                    continue
                n = _num(m)
                if n is not None and n not in (total, total - covered_guides):
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d distinct guide(s) "
                                    "covered by a field report)"
                                    % (name, lineno, m.group(0), total - covered_guides,
                                       total, covered_guides))


def guide_h1(path):
    """First H1 text of a guide, lower-cased and stripped, or '' if none."""
    return repo_model.guide_h1(path).lower()


# The register schema, in the order it must appear. The five classifications
# are the complete evidence model; the field-report count is derived from
# field-reports/*.md. A register missing any of them cannot be validated, and
# a check that silently accepted it is exactly the defect C8 exists to stop.
REGISTER_COLUMNS = [
    "Guide",
    "Manufacturer-confirmed",
    "Field-verified",
    "Independently corroborated",
    "Community-reported",
    "Unresolved",
    "Field reports",
]


def register_header(text):
    """(line index, header cells) of the register table, or (None, None)."""
    for i, ln in enumerate(text.splitlines()):
        if re.match(r"^\|\s*Guide\s*\|", ln):
            return i, [c.strip() for c in split_row(ln)]
    return None, None


def check_register_schema(text, problems):
    """C8: every required register column present, in order."""
    hdr_idx, header = register_header(text)
    if hdr_idx is None:
        problems.append("docs/UNRESOLVED-REGISTER.md: no '| Guide |' table header; "
                        "the register schema cannot be evaluated")
        return
    norm = [re.sub(r"\s+", " ", c.strip().lower()) for c in header]
    want = [c.lower() for c in REGISTER_COLUMNS]
    missing = [c for c in REGISTER_COLUMNS if c.lower() not in norm]
    if missing:
        problems.append(
            "docs/UNRESOLVED-REGISTER.md: register table is missing required "
            "column(s) %s; the complete schema is %s"
            % (missing, REGISTER_COLUMNS))
    elif norm != want:
        problems.append(
            "docs/UNRESOLVED-REGISTER.md: register columns are %s but the "
            "required order is %s; counts would be read against the wrong "
            "columns" % (header, REGISTER_COLUMNS))


def register_rows(text):
    """[(label, cells)] for the register table body, separator row excluded."""
    hdr_idx, _hdr = register_header(text)
    if hdr_idx is None:
        return []
    out = []
    for ln in text.splitlines()[hdr_idx + 1:]:
        if not ln.strip().startswith("|"):
            break
        cells = [c.strip() for c in split_row(ln)]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            continue
        if len(cells) < 2:
            continue
        out.append((cells[0], cells))
    return out


def resolve_guide(row_label, guides, mapping):
    """The guides a register row LABEL identifies (one = unambiguous).

    A row with an FG tag resolves through the index to that FG's guide. A row
    without a tag resolves only if its normalised label equals exactly one
    guide's filename stem or H1. Nothing fuzzy: a label that "contains" a
    model name, or that merely resembles one, resolves to nothing and is
    reported as ambiguous rather than guessed.
    """
    by_fg = {}
    for g in guides:
        fg = mapping.get(repo_model.guide_relpath(g))
        if fg is not None:
            by_fg.setdefault(fg, []).append(g)
    tags = {int(t) for t in re.findall(r"\(fg(\d{3})\)", row_label.lower())}
    if tags:
        hits = []
        for t in tags:
            hits.extend(by_fg.get(t, []))
        return hits
    stem_hits = []
    for g in guides:
        stem = os.path.splitext(os.path.basename(g))[0]
        h1 = repo_model.guide_h1(g)
        if repo_model.row_identifies(row_label, stem, h1, -1):
            stem_hits.append(g)
    return stem_hits


def check_register(guides, mapping, problems):
    text = repo_model.read(os.path.join(REPO, "docs", "UNRESOLVED-REGISTER.md"))
    check_register_schema(text, problems)
    reports = repo_model.field_reports(mapping)

    # --- C5: exactly one row per canonical FG ----------------------------
    # Rows are compared by the GUIDE they resolve to, not by label text: two
    # rows for one guide under different labels used to pass because only
    # identical labels were treated as duplicates.
    rows = register_rows(text)
    row_of = []
    seen_guides = {}
    defined = repo_model.indexed_fg_tokens()
    for label, _cells in rows:
        tags = re.findall(r"\(fg(\d{3}a?)\)", label.lower())
        orphan = [t for t in tags if t.isdigit() and t not in defined]
        if orphan:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' names FG%s, which has no "
                "guide in docs/EQUIPMENT-INDEX.md; an orphaned row must be removed"
                % (label, orphan[0].upper()))
            row_of.append((label, None))
            continue
        hits = resolve_guide(label, guides, mapping)
        if not hits:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' is ambiguous - its label "
                "resolves to no numbered guide (no FG tag, and neither a guide "
                "filename stem nor a guide H1)" % label)
            row_of.append((label, None))
            continue
        if len(hits) > 1:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' is ambiguous - its label "
                "resolves to %d guides (%s)"
                % (label, len(hits), ", ".join(rel(h) for h in hits)))
            row_of.append((label, None))
            continue
        g = hits[0]
        fg = mapping.get(repo_model.guide_relpath(g))
        tagged = re.findall(r"\(fg(\d{3})\)", label.lower())
        if tagged and fg is not None and int(tagged[0]) != fg:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' resolves to %s (FG%03d) "
                "but is labelled FG%s" % (label, rel(g), fg, tagged[0].upper()))
            row_of.append((label, None))
            continue
        if g in seen_guides:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: duplicate register row for %s%s: "
                "'%s' and '%s' both resolve to it; one FG must have exactly one row"
                % (rel(g), " (FG%03d)" % fg if fg else "",
                   seen_guides[g], label))
            row_of.append((label, g))
            continue
        seen_guides[g] = label
        row_of.append((label, g))
    for g in guides:
        if g not in seen_guides:
            fg = mapping.get(repo_model.guide_relpath(g))
            problems.append("docs/UNRESOLVED-REGISTER.md: no row for %s%s"
                            % (rel(g), " (FG%03d)" % fg if fg else ""))

    # --- column positions by header NAME, never by fixed index -----------
    hdr_idx, header = register_header(text)
    if hdr_idx is None or len(header) != len(REGISTER_COLUMNS):
        # A missing/misordered column already failed C8; counts cannot be
        # read against it, so stop here rather than mis-index.
        return
    col = {re.sub(r"\s+", " ", c.strip().lower()): i for i, c in enumerate(header)}
    num_cols = [col[c.lower()] for c in REGISTER_COLUMNS[1:6]]
    fr_idx = col.get("field reports")

    reg_counts, reg_fr = {}, {}
    for label, cells in rows:
        vals, malformed = {}, []
        for ci in num_cols:
            cell = cells[ci] if ci < len(cells) else ""
            if re.fullmatch(r"-?\d+", cell):
                vals[ci] = int(cell)
            else:
                malformed.append((header[ci], cell))
        if malformed:
            if repo_model.norm_label(label):
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' has non-numeric "
                    "count cell(s) %s; a malformed register row must not be "
                    "skipped" % (label, malformed))
            continue
        if fr_idx is not None:
            fr_cell = cells[fr_idx] if fr_idx < len(cells) else ""
            if re.fullmatch(r"-?\d+", fr_cell):
                reg_fr[label.lower()] = int(fr_cell)
            else:
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' has a non-numeric "
                    "field-report count %r" % (label, fr_cell))
        reg_counts[label.lower()] = tuple(vals[ci] for ci in num_cols)

    # --- per-guide marker counts and field-report counts -----------------
    def five_dim(row):
        return tuple("n/a" if v is None else v for v in row)

    for label, g in row_of:
        if g is None:
            continue
        key = label.lower()
        if key not in reg_counts:
            continue
        c = repo_model.counts(g)
        actual = tuple(c[m] for m in repo_model.MARKERS)
        if actual != reg_counts[key]:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' says %s but the guide "
                "body measures %s (Manufacturer, Field, Corroborated, "
                "Community, Unresolved)" % (label, five_dim(reg_counts[key]),
                                            five_dim(actual)))
        fg = mapping.get(repo_model.guide_relpath(g))
        if fg is not None and key in reg_fr:
            want_fr = reports["by_fg"].get(fg, 0)
            if reg_fr[key] != want_fr:
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' claims %d field "
                    "report(s) but %d published report(s) name FG%03d"
                    % (label, reg_fr[key], want_fr, fg))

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
    # TWO distinct numbers, never one:
    #   total_reports  - number of field-report files
    #   covered_guides - number of DISTINCT guides with at least one report
    # Every check that means "guides with a documented installation" uses
    # covered_guides. Adding a second report for a guide already covered moves
    # total_reports and must NOT move covered_guides. Both are measured by
    # tools/repo_model.py, the same implementation the generator uses.
    reports = repo_model.field_reports(mapping)
    covered_guides = reports["covered_guides"]
    for _fn, _links in reports["unresolved"]:
        problems.append(
            "field-reports/%s: no Related-guide link resolves to a numbered guide "
            "(links: %s); the report cannot be counted against any guide"
            % (_fn, ", ".join(_links) or "none"))

    check_tables(files, problems)
    check_changelog(problems, warnings)
    check_banners(files, problems)
    check_prose_counts(total, covered_guides, problems)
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
            tags, _source = release_tags()
            print("Consistency checks clean: %d markdown files, %d guides in the "
                  "index, %d guide files, %d field report(s) covering %d distinct "
                  "guide(s), newest release %s."
                  % (len(files), total, len(guides), reports["total_reports"],
                     covered_guides, tags[-1] if tags else "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
