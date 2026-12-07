#!/usr/bin/env python3
"""rewrite_s13.py -- regenerate a guide's section 13 table from measured markers.

Five classifications only. Reads the body (sections before 13), counts markers per
literal "## N." section, and replaces the table under "## 13." with a freshly computed
one, including the per-section cell. This is a build step, not a hand edit.

SECTION 0 IS NEVER RENUMBERED. Text before the first "## 1." heading (title, summary,
legend) is attributable to no numbered section. At most one of the five approved
labels exists for it -- "preamble" -- and only if a marker is actually there. The
generator never silently folds a preamble marker into section 1: any preamble marker
is counted in the row total, labelled "preamble (x)", and reported on stderr with a
warning so the author can move the claim to the section it belongs to.

WARNING - THIS SCRIPT REWRITES GUIDES IN PLACE. It is a build/generation
step, not a validator. Running it modifies guide files on disk; review
`git diff` before committing. The read-only checks are validate_guides.py,
check_sections.py and check_structure.py.
"""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")
MARKERS = ["Manufacturer-confirmed", "Field-verified", "Independently corroborated",
           "Community-reported", "Unresolved"]
MARKER_RE = re.compile(r"\[(?:" + "|".join(re.escape(m) for m in MARKERS) + r")\]")
LEGEND_RE = re.compile(r"^\| *`?\[[A-Za-z ().-]+\]`? *\|.*$", re.M)
SECTION_RE = re.compile(r"^## (\d+)\. ", re.M)
TABLE_START_RE = re.compile(r"^\| Classification \| Count \|", re.M)


def guides():
    for root, dirs, files in os.walk(DOCS):
        for fn in sorted(files):
            if fn.endswith(".md") and fn not in ("README.md", "EQUIPMENT-INDEX.md",
                                                 "UNRESOLVED-REGISTER.md") \
                    and not fn.startswith("_"):
                yield os.path.join(root, fn)


def count_section(text):
    res = {m: 0 for m in MARKERS}
    for m in MARKER_RE.finditer(text):
        res[m.group(0)[1:-1]] += 1
    return res


def split(body):
    """{section_number: text} for literal '## N.' sections; returns (preamble, sections)."""
    heads = [(int(m.group(1)), m.start()) for m in SECTION_RE.finditer(body)]
    if not heads:
        return body, {}
    preamble = body[:heads[0][1]]
    out = {}
    for i, (num, pos) in enumerate(heads):
        end = heads[i + 1][1] if i + 1 < len(heads) else len(body)
        out[num] = body[pos:end]
    return preamble, out


def rewrite(path):
    text = open(path, encoding="utf-8").read()
    m13 = re.search(r"^## 13\. .*$", text, re.M)
    if not m13:
        return "no section 13"
    m14 = re.search(r"^## 14\. .*$", text[m13.end():], re.M)
    if not m14:
        return "no section 14"
    s13_start = m13.start()
    s14_start = m13.end() + m14.start()

    body = LEGEND_RE.sub("", text[:s13_start])
    preamble, secs = split(body)

    per = {k: {} for k in MARKERS}
    pre_counts = count_section(preamble)
    for k, v in pre_counts.items():
        if v:
            # No section number is invented. The only label a preamble claim can
            # get is "preamble", and it never reaches the §N numbering.
            per[k]["preamble"] = v
    for num in sorted(secs):
        for k, v in count_section(secs[num]).items():
            if v:
                per[k][num] = per[k].get(num, 0) + v

    rows = []
    for k in MARKERS:
        total = sum(per[k].values())
        if total:
            parts = []
            if "preamble" in per[k]:
                parts.append("preamble (%d)" % per[k]["preamble"])
            parts.extend("\u00a7%d (%d)" % (n, per[k][n])
                         for n in sorted(x for x in per[k] if isinstance(x, int)))
            bd = ", ".join(parts)
        else:
            bd = "none"
        rows.append("| %s | %d | %s |" % (k, total, bd))

    if any(pre_counts.values()):
        sys.stderr.write(
            "WARNING %s: %d marker(s) in the preamble (section 0): %s. "
            "They are counted once as 'preamble'; move them into the section they "
            "belong to, or the summary is stating a classified claim nowhere.\n"
            % (os.path.relpath(path, REPO), sum(pre_counts.values()),
               ", ".join("%s=%d" % (k, v) for k, v in pre_counts.items() if v)))

    table = "| Classification | Count | Per-section breakdown |\n|---|---|---|\n" + "\n".join(rows)
    block = text[s13_start:s14_start]
    tm = TABLE_START_RE.search(block)
    if not tm:
        return "no table"

    rest = block[tm.start():]
    lines = rest.split("\n")
    keep = []
    for i, line in enumerate(lines):
        if i > 0 and not line.startswith("|"):
            break
        keep.append(line)
    old_table = "\n".join(keep)

    # table, one blank line, then the next heading
    new_block = block.replace(old_table, table + "\n", 1)
    new_block = new_block.rstrip("\n") + "\n\n"

    if new_block == block:
        # Already up to date: nothing to write. Not an error.
        print("  %-44s %s  (unchanged)" % (os.path.relpath(path, REPO),
              "  ".join("%s=%d" % (k, sum(per[k].values())) for k in MARKERS)))
        return None

    text = text[:s13_start] + new_block + text[s14_start:]
    open(path, "w", encoding="utf-8").write(text)
    print("  %-44s %s" % (os.path.relpath(path, REPO),
          "  ".join("%s=%d" % (k, sum(per[k].values())) for k in MARKERS)))
    return None


if __name__ == "__main__":
    bad = 0
    for g in sorted(guides()):
        err = rewrite(g)
        if err:
            bad += 1
            print("ERR", os.path.relpath(g, REPO), err)
    sys.exit(1 if bad else 0)
