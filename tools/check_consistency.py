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


def check_prose_counts(total, reported, problems):
    if not total:
        return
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
                # "N guides remain untested" is the uncovered count, i.e.
                # total minus the guides with a documented installation.
                want = total - reported
                if n is not None and n != want:
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d published from field "
                                    "reports)"
                                    % (name, lineno, m.group(0), want, total, reported))
                # Claimed at the uncovered expected value: keep the generic
                # PROSE_GUIDES pass from re-checking it against total. The span
                # runs to the end of the line (not a fixed window) so the later
                # "have no firsthand evidence" words are covered too.
                skip_spans.append((m.start(), len(line)))
            for m in DOC_ABSENT_RE.finditer(line):
                # "... guides have no documented installation": remainder claim.
                # Left for the generic "N guides" pass, which now compares it
                # against total - reported; only the "of the N" form is checked
                # here (the generic pass cannot see it as a bare remainder).
                if m.group("m") is not None and int(m.group("m")) != total:
                    problems.append("%s:%d: '%s' but the index lists %d guides"
                                    % (name, lineno, m.group(0), total))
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
                elif n is not None and n != total - reported:
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d published from field "
                                    "reports)"
                                    % (name, lineno, m.group(0), total - reported,
                                       total, reported))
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
                if n is not None and n not in (total, total - reported):
                    problems.append("%s:%d: '%s' but %d guides have no documented "
                                    "installation (of %d; %d published from field "
                                    "reports)"
                                    % (name, lineno, m.group(0), total - reported,
                                       total, reported))


def guide_h1(path):
    """First H1 text of a guide, lower-cased and stripped, or '' if none."""
    for line in read(path).splitlines():
        if line.startswith("# "):
            return line[2:].strip().lower()
    return ""


def check_register(guides, mapping, problems):
    text = read(os.path.join(REPO, "docs", "UNRESOLVED-REGISTER.md"))
    # Which FG each published field report points at, from its "Related guide"
    # link. Used to validate the register's field-report column.
    _reports_by_fg = {}
    _frdir = os.path.join(REPO, "field-reports")
    for _fn in sorted(os.listdir(_frdir)):
        if not _fn.endswith(".md") or _fn == "README.md":
            continue
        _body = read(os.path.join(_frdir, _fn))
        for _link in re.findall(r"\]\(\.\./docs/([^)]+\.md)\)", _body):
            _fg = mapping.get(_link.replace("\\", "/"))
            if _fg is not None:
                _reports_by_fg[_fg] = _reports_by_fg.get(_fg, 0) + 1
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
        # All five positions, in canonical order, including Corroborated.
        return tuple(body.count("[%s]" % m) for m in names)

    # The register table is located by its header line, so a malformed row can
    # be distinguished from prose that merely starts with a pipe.
    reg_lines = text.splitlines()
    hdr_idx = next((i for i, ln in enumerate(reg_lines)
                    if re.match(r"^\|\s*Guide\s*\|", ln)), None)
    reg_counts = {}
    reg_fr = {}
    if hdr_idx is not None:
        header = [c.strip() for c in split_row(reg_lines[hdr_idx])]
        corr_idx = next((i for i, c in enumerate(header)
                         if "Independently corroborated" in c), None)
        has_corr = corr_idx is not None
        # Numeric columns are every header column after the label except the
        # field-reports column.
        num_cols = [i for i, c in enumerate(header)
                    if i > 0 and "field report" not in c.lower()]
        fr_idx = next((i for i, c in enumerate(header)
                       if "field report" in c.lower()), None)
        for ln in reg_lines[hdr_idx + 1:]:
            if not ln.strip().startswith("|"):
                break
            cells = [c.strip() for c in split_row(ln)]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue  # the |---| separator row
            if len(cells) < 2:
                continue
            label = cells[0]
            vals, malformed = {}, []
            for ci in num_cols:
                cell = cells[ci] if ci < len(cells) else ""
                if re.fullmatch(r"-?\d+", cell):
                    vals[ci] = int(cell)
                else:
                    malformed.append((ci, cell))
            if malformed:
                # A data row (non-empty label) with a non-integer count cell
                # used to be skipped silently. That let a malformed row pass.
                if _norm(label):
                    problems.append(
                        "docs/UNRESOLVED-REGISTER.md: row '%s' has non-numeric "
                        "count cell(s) %s; a malformed register row must not be "
                        "skipped" % (label, malformed))
                continue
            key = _norm(label)
            if key in reg_counts:
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: duplicate register row label "
                    "'%s' (normalised '%s'); two rows cover the same guide and "
                    "the second would silently overwrite the first" % (label, key))
            if has_corr:
                # Columns are (label, M, F, C, Cr, U, reports) by header.
                five = (vals[num_cols[0]], vals[num_cols[1]], vals[num_cols[2]],
                        vals[num_cols[3]], vals[num_cols[4]])
            else:
                # Columns are (label, M, F, C, U, reports): Corroborated is
                # absent, recorded as None so the check can call it out.
                five = (vals[num_cols[0]], vals[num_cols[1]], None,
                        vals[num_cols[2]], vals[num_cols[3]])
            # The field-report count is generated from field-reports/*.md but was
            # never validated: a row could claim 7 reports while only 1 existed and
            # every check passed. Validate it like the other numeric columns.
            if fr_idx is not None:
                fr_cell = cells[fr_idx] if fr_idx < len(cells) else ''
                if re.fullmatch(r'-?\d+', fr_cell):
                    reg_fr[key] = int(fr_cell)
                else:
                    problems.append(
                        "docs/UNRESOLVED-REGISTER.md: row '%s' has a "
                        "non-numeric field-report count %r" % (label, fr_cell))
            reg_counts[key] = five

    def five_dim(row):
        # Render a register row for an error message; a missing Corroborated
        # value is shown as 'n/a' rather than Python's None.
        return tuple("n/a" if v is None else v for v in row)

    # A row whose Corroborated cell is absent (register not yet regenerated)
    # carries None there: compare the four shared columns and flag the gap.
    unmatched = set(reg_counts)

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
        unmatched.discard(hit)

        actual = _measured(g)
        stored = reg_counts[hit]
        if stored[2] is None:
            # No Corroborated column in the register. Compare the four shared
            # columns; a nonzero corroborated count cannot be validated through
            # the register and is reported explicitly.
            if (actual[0], actual[1], actual[3], actual[4]) != (stored[0], stored[1], stored[3], stored[4]):
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' says %s but the guide "
                    "body measures %s (Manufacturer, Field, Corroborated, "
                    "Community, Unresolved)" % (hit, five_dim(stored), actual))
            elif actual[2]:
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' has no Independently-"
                    "corroborated column but the guide body measures %d such "
                    "marker(s); they are unvalidated. Regenerate the register "
                    "with tools/rewrite_register.py" % (hit, actual[2]))
            continue
        if actual != stored:
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' says %s but the guide "
                "body measures %s (Manufacturer, Field, Corroborated, "
                "Community, Unresolved)" % (hit, stored, actual))

        # The field-report count is not a body marker: it is derived from
        # field-reports/*.md. Validate it against that count so a row cannot
        # claim more reports than exist.
        if hit in reg_fr and fg is not None:
            want_fr = _reports_by_fg.get(fg, 0)
            if reg_fr[hit] != want_fr:
                problems.append(
                    "docs/UNRESOLVED-REGISTER.md: row '%s' claims %d field "
                    "report(s) but %d published report(s) name FG%03d"
                    % (hit, reg_fr[hit], want_fr, fg))

    # A register row that matched no guide is leftover coverage (usually a
    # guide deleted or renamed). Report it rather than leaving it inert.
    for key in sorted(unmatched):
        if any("fg" in key for _ in [0]) and re.search(r"\(fg\d{3}\)", key):
            problems.append(
                "docs/UNRESOLVED-REGISTER.md: row '%s' matches no guide file; "
                "re-run tools/rewrite_register.py" % key)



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
            tags, _source = release_tags()
            print("Consistency checks clean: %d markdown files, %d guides in the "
                  "index, %d guide files, newest release %s."
                  % (len(files), total, len(guides), tags[-1] if tags else "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
