#!/usr/bin/env python3
"""Regenerate the UNRESOLVED-REGISTER status table from measured marker counts.

The table is derived, never typed. Reads every guide with validate_guides.py
machinery and rewrites the single status table in docs/UNRESOLVED-REGISTER.md
so the numbers cannot drift from the guides.

WARNING - THIS SCRIPT REWRITES GUIDES IN PLACE. It is a build/generation
step, not a validator. Running it modifies guide files on disk; review
`git diff` before committing. The read-only checks are validate_guides.py,
check_sections.py and check_structure.py.
"""
import os, re, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
from validate_guides import (MARKERS, count_markers, find_guides, section13_block)

# Display order and labels for the register table.
ORDER = [
    ("docs/verizon-fios/cr1000a.md", "CR1000A"),
    ("docs/verizon-fios/cr1000b.md", "CR1000B"),
    ("docs/verizon-fios/g3100.md", "G3100"),
    ("docs/verizon-fios/g1100.md", "G1100"),
    ("docs/verizon-fios/mi424wr.md", "MI424WR"),
    ("docs/verizon-fios/westell-9100em.md", "Westell 9100EM"),
    ("docs/optimum-cablevision/altice-one.md", "Altice One"),
    ("docs/optimum-cablevision/tm1602g.md", "TM1602G"),
    ("docs/optimum-cablevision/tm3402.md", "TM3402 (FG012)"),
    ("docs/optimum-cablevision/sagemcom-5260cv.md", "F@st 5260CV (FG013)"),
    ("docs/optimum-cablevision/tg1672g.md", "TG1672G (FG014)"),
    ("docs/optimum-cablevision/ubc1319.md", "UBC1319 (FG015)"),
    ("docs/optimum-cablevision/ubc1322.md", "UBC1322 (FG016)"),
    ("docs/optimum-cablevision/ubc1326.md", "UBC1326 (FG017)"),
    ("docs/optimum-cablevision/customer-owned-docsis31.md", "Customer-owned DOCSIS 3.1 (FG018)"),
    ("docs/optimum-cablevision/legacy-cablevision-tv.md", "Legacy Cablevision TV (FG019)"),
    ("docs/optimum-cablevision/gr140dg.md", "Fiber Gateway GR140DG (FG021)"),
    ("docs/optimum-cablevision/gr240bg.md", "Fiber Gateway GR240BG (FG022)"),
    ("docs/optimum-cablevision/gateway-5.md", "Gateway 5 (FG023)"),
    ("docs/optimum-cablevision/gateway-6.md", "Gateway 6 (FG024)"),
    ("docs/optimum-cablevision/gateway-6-max.md", "Fiber Gateway 6 Max (FG025)"),
    ("docs/verizon-fios/legacy-tv.md", "Legacy TV (FG007)"),
    ("docs/verizon-fios/vms1100-ipc1100.md", "Quantum TV VMS1100/IPC1100 (FG008)"),
    ("docs/verizon-fios/vms4100-ipc4100.md", "Fios TV One VMS4100/IPC4100 (FG009)"),
    ("docs/verizon-fios/fios-tv-plus.md", "Fios TV+ VMS4100ATV/Stream (FG010)"),
]

HEADER = ("| Guide | Manufacturer-confirmed | Field-verified | Community-reported | Unresolved | Field reports |\n"
          "|---|---|---|---|---|---|\n")


def counts(path):
    text = open(os.path.join(REPO, path), encoding="utf-8", errors="replace").read()
    s13 = section13_block(text)
    upto = s13[0] if s13 else None
    return count_markers(text, upto=upto)


def main():
    rows = []
    for path, label in ORDER:
        full = os.path.join(REPO, path)
        if not os.path.exists(full):
            print("MISSING guide:", path, file=sys.stderr)
            return 1
        c = counts(path)
        rows.append("| %s | %d | %d | %d | %d | 0 |"
                    % (label, c["Manufacturer-confirmed"], c["Field-verified"],
                       c["Community-reported"], c["Unresolved"]))
    table = HEADER + "\n".join(rows)

    reg = os.path.join(REPO, "docs/UNRESOLVED-REGISTER.md")
    text = open(reg, encoding="utf-8").read()
    # Replace the FIRST status table only; leave any other table alone.
    start = text.find("| Guide | Manufacturer-confirmed")
    if start == -1:
        print("no status table found", file=sys.stderr)
        return 1
    end = start
    while end < len(text) and (text[end] != "\n" or text[end:end+2] != "\n\n"):
        end += 1
    old = text[start:end]
    # Guard: refuse if there is more than one status table.
    if text.count("| Guide | Manufacturer-confirmed") != 1:
        print("register has %d status tables, expected 1 - refusing to write"
              % text.count("| Guide | Manufacturer-confirmed"), file=sys.stderr)
        return 1
    # Preserve rows that are not guide rows (there should be none between).
    tmp = tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False,
                                       dir=os.path.dirname(reg), suffix=".tmp")
    try:
        tmp.write(text[:start] + table + text[end:])
        tmp.close()
        os.replace(tmp.name, reg)
    except Exception:
        tmp.close()
        os.unlink(tmp.name)
        raise
    print("regenerated %d status rows" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())