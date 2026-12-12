#!/usr/bin/env python3
"""Regression tests for the repository validators.

Each test rebuilds a defect found in the 2026-12-11 public audit inside a
throwaway copy of this repository and asserts that a validator now catches it.
The defects are taken verbatim where possible:

  D-01  docs/verizon-fios/cr1000b.md §14 row 3 had 4 cells in a 5-column table
  D-02  docs/optimum-cablevision/altice-one.md §1 "Mini" row had 2 of 3 cells
  V-02  README banner said "Twenty-five guides remain untested" with 27 guides
  V-04  docs/EQUIPMENT-INDEX.md said "All 27" / "Twenty-six" / "(25 of 25)"
  V-05  a guide dropped from the register (the FG027 omission)
  V-01  README banner branded v0.1 after v0.2 was released
  V-03  FG026/FG027 entries still under [Unreleased] with no dated 0.2 section
  L-01  "project research compilation" referenced from a public guide

Runs with plain python3, no third-party packages:

    python3 tools/test_validators.py          # run all tests
    python3 tools/test_validators.py -v       # verbose

Each test copies the working tree (tracked files + tools/) into a temp
directory and runs the real validator as a subprocess, so it tests the shipped
script, not a re-implementation of it.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = os.path.join(REPO, "tools", "check_consistency.py")


def sandbox():
    """Copy the working tree into a temp dir and return its path."""
    tmp = tempfile.mkdtemp(prefix="rbpfg-test-")
    ignore = shutil.ignore_patterns(".git", "__pycache__", "*.pyc")
    dest = os.path.join(tmp, "repo")
    shutil.copytree(REPO, dest, ignore=ignore)
    # A tag is needed for the banner/CHANGELOG checks; the copy has no .git.
    subprocess.run(["git", "init", "-q"], cwd=dest, check=True)
    subprocess.run(["git", "add", "-A"], cwd=dest, check=True)
    subprocess.run(["git", "-c", "user.email=t@example.invalid", "-c",
                    "user.name=test", "commit", "-qm", "base"],
                   cwd=dest, check=True)
    subprocess.run(["git", "tag", "v0.2"], cwd=dest, check=True)
    return dest


def mutate(root, relpath, old, new, count=1):
    path = os.path.join(root, relpath)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert old in text, "fixture text not found in %s: %r" % (relpath, old[:60])
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text.replace(old, new, count))


def run_check(root):
    proc = subprocess.run([sys.executable, os.path.join(root, "tools",
                                                        "check_consistency.py")],
                          cwd=root, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


class ConsistencyChecks(unittest.TestCase):
    def setUp(self):
        self.root = sandbox()

    def tearDown(self):
        shutil.rmtree(os.path.dirname(self.root), ignore_errors=True)

    def assertCaught(self, needle):
        code, out = run_check(self.root)
        self.assertEqual(code, 1, "validator passed a defective tree:\n" + out)
        self.assertIn(needle, out)

    # --- baseline -------------------------------------------------------
    def test_clean_tree_passes(self):
        code, out = run_check(self.root)
        self.assertEqual(code, 0, out)

    # --- D-01 -----------------------------------------------------------
    def test_cr1000b_short_row_4_of_5(self):
        mutate(self.root, "docs/verizon-fios/cr1000b.md",
               "| 3 | This repository's Fios TV guides (FG009 VMS4100/IPC4100, "
               "FG010 VMS4100ATV) | This project | 2026-12-06 | Fios TV One / "
               "Fios TV+ model names only — no CR1000B claim rests on it |",
               "| 3 | Fios TV equipment reference | This project | VMS4100, "
               "IPC4100, VMS4100ATV model names |")
        self.assertCaught("cr1000b.md:455: table row has 4 cells, header has 5")

    # --- D-02 -----------------------------------------------------------
    def test_altice_one_short_row_2_of_3(self):
        mutate(self.root, "docs/optimum-cablevision/altice-one.md",
               "| Mini | Replacing an Altice One Mini (COL420OPTMINISWAP, opened "
               "for this revision) shows an RF coax port, a TV/OUT HDMI port, and "
               "an SD card slot | `[Manufacturer-confirmed]`",
               "| Mini | Replacing an Altice One Mini (COL420OPTMINISWAP, opened "
               "for this revision) `[Manufacturer-confirmed]`")
        self.assertCaught("altice-one.md:34: table row has 2 cells, header has 3")

    # --- V-02 -----------------------------------------------------------
    def test_readme_stale_word_count(self):
        # Verbatim V-02 sentence: the pre-v0.2 banner, which claimed 25 guides
        # in total and dropped the 27-guide context entirely.
        mutate(self.root, "README.md",
               "25 of the 27 guides have no\n> documented installation, and no guide is Field-verified.**",
               "Twenty-five guides remain untested and have no firsthand evidence.**")
        self.assertCaught("README.md:7: 'Twenty-five guides remain untested'")

    # --- V-04 -----------------------------------------------------------
    def test_index_three_way_count_disagreement(self):
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "- **Converted (25 of 27).**",
               "- **Converted (25 of 25).**")
        self.assertCaught("EQUIPMENT-INDEX.md")

    def test_index_all_n_claim(self):
        # Verbatim V-04 line 3: "All 27 numbered guides are converted".
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "Of the 27 numbered guides, FG001–FG025 are converted",
               "All 27 numbered guides are converted")
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "Of the 27 numbered guides, FG001–FG025 are marked **converted**",
               "FG001–FG026 are marked **converted**")
        self.assertCaught("EQUIPMENT-INDEX.md")

    def test_index_all_n_guides(self):
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "one of them. Of the 27 numbered guides,",
               "one of them. All 26 numbered guides are converted; of the 27,")
        self.assertCaught("All 26")

    # --- V-05 (register coverage) ---------------------------------------
    def test_register_missing_fg027(self):
        # Exactly the audit defect: guide file and index row exist, register
        # row for FG027 absent.
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| TW-210X-A ONT (FG027) | 0 | 0 | 19 | 6 | 1 |\n", "")
        self.assertCaught("no row for docs/verizon-fios/tw-210x-a.md")

    def test_register_missing_guide_without_fg_tag(self):
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 16 | 63 | 0 |\n", "")
        self.assertCaught("no row for docs/verizon-fios/g3100.md")

    # --- V-01 -----------------------------------------------------------
    def test_stale_v01_banner(self):
        mutate(self.root, "README.md",
               "**v0.2.1 — Preliminary research. Two field reports published.**",
               "**v0.1 — Preliminary research. One field report published.**")
        self.assertCaught("banner says v0.1")

    def test_new_field_report_moves_expected_counts(self):
        """Counts are derived from published reports, not hard-coded to 2.

        Adding a report must shift the expected "total - N" figure; if the
        checks were hard-coded to 2 this would silently keep passing.
        """
        src = os.path.join(self.root, "field-reports",
                           "2026-08-01-optimum-ubc1338.md")
        shutil.copyfile(src, os.path.join(self.root, "field-reports",
                                            "2099-01-01-synthetic.md"))
        # With 3 reports the canonical "25 of the 27" claim is now wrong.
        code, out = run_check(self.root)
        self.assertEqual(code, 1,
                         "adding a field report must invalidate the 25-of-27 "
                         "claim; if this passes the counts are hard-coded:"

                         + chr(10) + out)

    # --- FIXES FROM THE FINAL SIGN-OFF -------------------------------
    def test_register_stale_count_single_guide(self):
        """A regenerated register can carry a stale count for one guide."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 16 | 63 | 0 |",
               "| G3100 | 10 | 0 | 17 | 63 | 0 |")
        self.assertCaught("but the guide body measures")

    def test_register_stale_count_fg_label(self):
        """Rows labelled 'Name (FGnnn)' must be matched too, not skipped."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| TM3402 (FG012) | 0 | 0 | 2 | 63 | 0 |",
               "| TM3402 (FG012) | 0 | 0 | 9 | 63 | 0 |")
        self.assertCaught("but the guide body measures")

    def test_published_bare_count(self):
        """'Published (N).' has no 'of total' - it must still be checked."""
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "Published (2).", "Published (3).")
        self.assertCaught("guides have a published installation")

    def test_private_phrase_split_across_lines(self):
        """A phrase wrapped over a newline must not evade the private scan."""
        p = os.path.join(self.root, "docs", "EQUIPMENT-INDEX.md")
        with open(p, "a", encoding="utf-8") as fh:
            fh.write("\nThe source\n    research shows this.\n")
        code, out = run_check(self.root)
        self.assertEqual(code, 1, "wrapped private phrase was not caught:\n" + out)
        self.assertIn("split across a line break", out)

    # --- V-03 -----------------------------------------------------------
    def test_changelog_missing_dated_release(self):
        mutate(self.root, "CHANGELOG.md", "## [0.2] - 2026-12-11",
               "## [Unreleased]")
        self.assertCaught("no '## [0.2] - YYYY-MM-DD' dated section")

    # --- enumeration ----------------------------------------------------
    def test_guide_file_missing_from_index(self):
        os.unlink(os.path.join(self.root, "docs", "verizon-fios", "g1100.md"))
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "| FG004 | Verizon | [Quantum Gateway G1100](verizon-fios/g1100.md) "
               "| `docs/verizon-fios/g1100.md` | Verizon Fios | Router | converted |\n",
               "")
        # Index now has 26 rows for 26 files: still consistent. Put the row back
        # without the file to model a dangling index row, then with a gap.
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "| FG005 | Actiontec |",
               "| FG004 | Verizon | [Quantum Gateway G1100](verizon-fios/g1100.md) "
               "| `docs/verizon-fios/g1100.md` | Verizon Fios | Router | converted |\n"
               "| FG005 | Actiontec |")
        self.assertCaught("guide enumeration")

    # --- L-01 -----------------------------------------------------------
    def test_private_research_reference(self):
        mutate(self.root, "docs/verizon-fios/cr1000a.md",
               "**Derivation statement.** Consolidated from the external sources",
               "**Derivation statement.** Consolidated from project research and "
               "from the external sources")
        self.assertCaught("references 'project research'")


class RegisterGenerator(unittest.TestCase):
    """tools/rewrite_register.py must never shrink the register."""

    def setUp(self):
        self.root = sandbox()

    def tearDown(self):
        shutil.rmtree(os.path.dirname(self.root), ignore_errors=True)

    def rows(self):
        with open(os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md"),
                  encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        start = lines.index("| Guide | Manufacturer-confirmed | Field-verified | "
                            "Community-reported | Unresolved | Field reports |")
        n = 0
        for line in lines[start + 2:]:
            if not line.startswith("|"):
                break
            n += 1
        return n

    def run_generator(self):
        return subprocess.run(
            [sys.executable, os.path.join(self.root, "tools", "rewrite_register.py")],
            cwd=self.root, capture_output=True, text=True)

    def test_every_guide_gets_a_row(self):
        before = self.rows()
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(before, 27)
        self.assertEqual(self.rows(), 27)

    def test_field_report_counts_survive(self):
        self.run_generator()
        with open(os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md"),
                  encoding="utf-8") as fh:
            text = fh.read()
        self.assertIn("| UBC1338 (FG026) | 0 | 0 | 19 | 10 | 1 |", text)
        self.assertIn("| TW-210X-A ONT (FG027) | 0 | 0 | 19 | 6 | 1 |", text)

    def test_refuses_to_shrink(self):
        # Add a bogus row the generator cannot reproduce: it must refuse.
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 16 | 63 | 0 |\n",
               "| G3100 | 10 | 0 | 16 | 63 | 0 |\n| Bogus Guide | 0 | 0 | 0 | 0 | 0 |\n")
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
        self.assertIn("REFUSING", proc.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2 if "-v" in sys.argv else 1)
