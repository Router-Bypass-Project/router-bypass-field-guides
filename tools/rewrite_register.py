#!/usr/bin/env python3
"""rewrite_register.py -- regenerate docs/UNRESOLVED-REGISTER.md from guide markers.

Five classifications only. Counts come from the same measurement the section 13
tables use, so the register cannot drift from the guides.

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

ORDER = [
    ("docs/verizon-fios/cr1000a.md", "CR1000A"),
    ("docs/verizon-fios/cr1000b.md", "CR1000B"),
    ("docs/verizon-fios/g3100.md", "G3100"),
    ("docs/verizon-fios/g1100.md", "G1100"),
    ("docs/verizon-fios/mi424wr.md", "MI424WR"),
    ("docs/verizon-fios/westell-9100em.md", "Westell 9100EM"),
    ("docs/optimum-cablevision/altice-one.md", "Altice One"),
    ("docs/optimum-cablevision/tm1602g.md", "TM1602G"),
    ("docs/verizon-fios/legacy-tv.md", "Legacy TV (FG007)"),
    ("docs/verizon-fios/vms1100-ipc1100.md", "Quantum TV VMS1100/IPC1100 (FG008)"),
    ("docs/verizon-fios/vms4100-ipc4100.md", "Fios TV One VMS4100/IPC4100 (FG009)"),
    ("docs/verizon-fios/fios-tv-plus.md", "Fios TV+ VMS4100ATV/Stream (FG010)"),
    ("docs/optimum-cablevision/legacy-cablevision-tv.md", "Legacy Cablevision TV (FG019)"),
    ("docs/optimum-cablevision/gr140dg.md", "Fiber Gateway GR140DG (FG021)"),
    ("docs/optimum-cablevision/gr240bg.md", "Fiber Gateway GR240BG (FG022)"),
]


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


def main():
    rows = []
    for rel, label in ORDER:
        c = counts(os.path.join(DOCS, "..", rel))
        rows.append("| %s | %d | %d | %d | %d | 0 |" % (
            label, c["Manufacturer-confirmed"], c["Field-verified"],
            c["Community-reported"], c["Unresolved"]))
    reg = os.path.join(DOCS, "UNRESOLVED-REGISTER.md")
    text = open(reg, encoding="utf-8").read()
    start = text.index("| Guide |")
    end = text.index("\n\n", start)
    table = ("| Guide | Manufacturer-confirmed | Field-verified | Community-reported | Unresolved | Field reports |\n"
             "|---|---|---|---|---|---|\n" + "\n".join(rows))
    text = text[:start] + table + text[end:]
    open(reg, "w", encoding="utf-8").write(text)
    print(table)


if __name__ == "__main__":
    main()
