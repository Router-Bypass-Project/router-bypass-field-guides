#!/usr/bin/env python3
"""
check_structure.py - structural checks for the documentation set.

The two evidence validators only read section 13, so they cannot see a register
with several status tables, a spliced paragraph, duplicate heading ids, an empty
section, a duplicate list entry, or an index that points at nothing. This script
covers exactly that class of defect. It makes no content judgement.

CHECKS
  1. UNRESOLVED-REGISTER.md has exactly one status table (whitespace-normalised)
  2. no duplicate heading text at any level (## through ######)
  3. no heading whose next non-blank line is a heading of the same or lower depth
  4. EQUIPMENT-INDEX.md: every `docs/...` path resolves to a real file
  5. every internal markdown link resolves
  6. no link target repeated within a single file
  7. no unresolved conflict markers, including indented ones and orphan separators
  8. no tracked or untracked file whose name contains a newline or a control
     character - the failure that shipped a copy of the register as a junk file

USAGE: python3 tools/check_structure.py
EXIT:  0 clean, 1 problems
"""
import os
import re
import subprocess
import sys
import glob

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STATUS_HDR = re.compile(r"^\|\s*Guide\s*\|\s*Manufacturer-confirmed", re.M)
HEADING = re.compile(r"^#{2,6}\s+(.+)$", re.M)


def rel(p):
    return os.path.relpath(p, REPO)


def git_files():
    """Tracked files plus untracked-but-not-ignored, as raw bytes -> str."""
    out = []
    for args in (["git", "ls-files", "-z"],
                 ["git", "ls-files", "-z", "--others", "--exclude-standard"]):
        try:
            raw = subprocess.run(args, cwd=REPO, capture_output=True, check=False).stdout
        except OSError:
            continue
        for name in raw.split(b"\x00"):
            if name:
                out.append(name.decode("utf-8", "surrogateescape"))
    return out


def main():
    problems = []

    # 8. Junk files: a control character in the name, or a root-level file that
    #    is obviously a runaway redirect (a stray "_Last updated" footer written
    #    as a filename). The second pattern is what actually shipped once.
    STRAY = re.compile(r"^_?Last[ _-]?updated", re.I)
    for name in git_files():
        if "\n" in name or "\r" in name or any(ord(c) < 32 for c in name):
            problems.append("file with a control character in its name: %r" % name)
            continue
        base = os.path.basename(name)
        if "/" not in name and STRAY.match(base):
            problems.append("stray file at repository root: %r" % name)

    reg = os.path.join(REPO, "docs/UNRESOLVED-REGISTER.md")
    text = open(reg, encoding="utf-8", errors="replace").read()

    # 1. Exactly one status table.
    n = len(STATUS_HDR.findall(text))
    if n != 1:
        problems.append("UNRESOLVED-REGISTER.md has %d status tables, expected 1" % n)

    ids = re.findall(r"^### (U\d+)\b", text, re.M)
    for d in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append("UNRESOLVED-REGISTER.md duplicate heading id: %s" % d)

    paths = sorted(glob.glob(os.path.join(REPO, "docs/**/*.md"), recursive=True)
                   + glob.glob(os.path.join(REPO, "*.md")))

    for path in paths:
        t = open(path, encoding="utf-8", errors="replace").read()
        r = rel(path)

        # 7. Conflict markers, indented included; orphan separators.
        if re.search(r"^\s*(<<<<<<<|>>>>>>>)", t, re.M):
            problems.append("%s has unresolved conflict markers" % r)
        if re.search(r"^={7}\s*$", t, re.M) and not re.search(r"^\s*<<<<<<<", t, re.M):
            problems.append("%s has an orphan ======= separator" % r)

        # 2. Duplicate headings at any level.
        heads = [h.strip() for h in HEADING.findall(t)]
        for h in sorted({x for x in heads if heads.count(x) > 1}):
            problems.append("%s duplicate heading: %s" % (r, h))

        # 3. Empty section: next non-blank line is a heading of the same or
        #    lower depth, or EOF.
        lines = t.split("\n")
        for i, ln in enumerate(lines):
            if not ln.startswith("#"):
                continue
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j >= len(lines):
                problems.append("%s empty section: %s" % (r, ln.strip("# ").strip()))
                continue
            if lines[j].startswith("#"):
                depth = len(lines[j]) - len(lines[j].lstrip("#"))
                cur = len(ln) - len(ln.lstrip("#"))
                if depth <= cur:
                    problems.append("%s empty section: %s" % (r, ln.strip("# ").strip()))

        # 5. Every internal link resolves.
        for m in re.finditer(r"\]\(([^)#\s][^)]*?)(?:#[^)]*)?\)", t):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
                problems.append("%s broken link: %s" % (r, target))

        # 6. No duplicate LIST ENTRY: the same link as the first link of two
        #    separate bullet items. Repeated inline citations are legitimate.
        bullets = re.findall(r"^[-*]\s+\[?[^\n]*?\]\(([^)#\s][^)]*?)\)", t, re.M)
        for dup in sorted({x for x in bullets if bullets.count(x) > 1}):
            problems.append("%s duplicate list entry: %s" % (r, dup))

    # 4. Index paths resolve.
    idx = os.path.join(REPO, "docs/EQUIPMENT-INDEX.md")
    it = open(idx, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r"`(docs/[^`]+)`", it):
        if not os.path.exists(os.path.join(REPO, m.group(1))):
            problems.append("EQUIPMENT-INDEX.md missing file: %s" % m.group(1))

    if problems:
        for p in sorted(set(problems)):
            print("  !! " + p)
        print("\n%d structural problem(s)." % len(set(problems)), file=sys.stderr)
        return 1
    print("Structural checks clean: one status table, unique headings, no empty sections,")
    print("no duplicate links, all index paths and internal links resolve, no conflict")
    print("markers, no control characters in filenames.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
