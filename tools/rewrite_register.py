#!/usr/bin/env python3
"""rewrite_register.py -- regenerate the table in docs/UNRESOLVED-REGISTER.md.

Every numbered guide under docs/*/ (not README, not _TEMPLATE, not the two
top-level index files) gets exactly one row, in FG order taken from
docs/EQUIPMENT-INDEX.md. No hand-maintained list: a guide that exists on disk
appears; every index FG must have exactly one row.

COUNTING RULES (see tools/repo_model.py, the single implementation shared with
tools/check_consistency.py):

  * The five classification columns are RECOMPUTED from each guide body on
    every run. A value already in the register is never preserved: a stale
    or wrong count must not survive regeneration.
  * The Field reports column is RECOMPUTED from field-reports/*.md: the
    number of published reports whose `Related guide` link resolves to that
    guide. Repeated links inside one report count once.
  * The generator writes exactly one row per FG. Rows are matched to guides by
    their FG tag in the existing label where one is present (labels are not
    renamed for churn), otherwise by the index label.

WARNING - THE ROW LABELS of existing rows are preserved where they carry an FG
tag; only the counts are rewritten. THE SCRIPT REWRITES docs/UNRESOLVED-REGISTER.md
IN PLACE. It is a build/generation step, not a validator. Review `git diff`
before committing. The read-only checks are validate_guides.py,
check_sections.py, check_structure.py and check_consistency.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repo_model

REGISTER = repo_model.REGISTER


def existing_labels():
    """Existing register rows -> ordered {label: None}, first occurrence only.

    Labels are kept so a rewrite does not rename rows written before the
    numbering. Duplicate labels are collapsed here; check_consistency.py is
    what makes a duplicate FAIL.
    """
    text = repo_model.read(REGISTER)
    start = text.index("| Guide |")
    end = text.index("\n\n", start)
    out = []
    for line in text[start:end].splitlines()[2:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and cells[0] and cells[0] not in out:
            out.append(cells[0])
    return out


def label_for(fg, index_label, prior_labels, path):
    """The label a row should carry.

    An existing label is reused in exactly two cases:
      * it carries this FG's tag ("Name (FG012)"), or
      * it is the only existing row that identifies this guide by the guide's
        own H1 heading ("Altice One" for "# Altice One / Altice One Mini").
    Otherwise the index label is used.

    Matching NEVER looks for a label that merely "resembles" the guide. That
    fuzzy matching (filename stem, word overlap over the whole table) is how a
    duplicate row under a different label used to survive. Rows are tied to
    guides by FG tag or by the guide's own H1 - nothing else.
    """
    h1 = repo_model.guide_h1(path)
    stem = os.path.splitext(os.path.basename(path))[0]
    tagged = [lbl for lbl in prior_labels
              if re.search(r"\(fg%03d\)" % fg, lbl.lower())]
    if tagged:
        return tagged[0]
    same = [lbl for lbl in prior_labels
            if repo_model.row_identifies(lbl, stem, h1, fg)]
    if len(same) == 1:
        return same[0]
    return index_label


def main():
    mapping = repo_model.index_map()
    labels = repo_model.index_labels()
    prior = existing_labels()
    reports = repo_model.field_reports(mapping)
    by_fg = reports["by_fg"]

    rows = []
    for fg in sorted(mapping.values()):
        # The index maps one path per FG; a duplicate index row for the same
        # FG is an enumeration defect the validator reports, not something
        # the generator silently picks a winner for.
        paths = [p for p, n in mapping.items() if n == fg]
        if len(paths) != 1:
            sys.stderr.write("REFUSING: FG%03d maps to %d guide files (%s)\n"
                             % (fg, len(paths), ", ".join(sorted(paths))))
            return 2
        path = os.path.join(repo_model.DOCS, paths[0])
        label = label_for(fg, labels.get(fg, "FG%03d" % fg), prior, path)
        c = repo_model.counts(path)
        pre = repo_model.preamble_marker_count(path)
        if pre:
            sys.stderr.write("WARNING %s: %d marker(s) in the preamble (section 0)\n"
                             % (os.path.basename(path), pre))
        rows.append((label, "%d | %d | %d | %d | %d" % (
            c["Manufacturer-confirmed"], c["Field-verified"],
            c["Independently corroborated"], c["Community-reported"],
            c["Unresolved"]), str(by_fg.get(fg, 0))))

    text = repo_model.read(REGISTER)
    start = text.index("| Guide |")
    end = text.index("\n\n", start)
    old_table = text[start:end]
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
    # Every guide keeps a row: a label that used to exist must still be
    # produced for the same FG. Labels are compared by FG tag, so a label the
    # generator chose not to reuse is only a rename, not lost coverage.
    old_tags = set()
    for line in old_table.splitlines()[2:]:
        m = re.search(r"\(fg(\d{3})\)", line.lower())
        if m:
            old_tags.add(int(m.group(1)))
    new_tags = set(mapping.values())
    lost = sorted(t for t in old_tags if t not in new_tags)
    if lost:
        sys.stderr.write("REFUSING: guides would lose their register row: %s\n"
                         % ", ".join("FG%03d" % t for t in lost))
        return 2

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
    print("%d rows -> %d rows; %d report(s), %d distinct guide(s) covered"
          % (old_rows, len(rows), reports["total_reports"],
             reports["covered_guides"]))
    print(table)
    return 0


if __name__ == "__main__":
    sys.exit(main())
