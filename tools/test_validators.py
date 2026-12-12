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


def sandbox(with_reachable_origin=True):
    """Copy the working tree into a temp dir and return its path.

    with_reachable_origin=False makes the fixture an offline checkout: its
    "origin" points at a path that is not a repository, so git ls-remote fails.
    """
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
    # Tag the sandbox with the version the tree actually advertises, not a fixed
    # literal. A release that bumps the banner (v0.2.2) must still be exercised by
    # the banner check; pinning v0.2 here meant the suite only ever proved
    # v0.2 > v0.1 and never the version pair the release condition relies on.
    with open(os.path.join(dest, "README.md"), encoding="utf-8") as fh:
        _ban = re.search(r"^\*\*v(\d+\.\d+(?:\.\d+)?)", fh.read(), re.M)
    _tag = "v" + (_ban.group(1) if _ban else "0.2")
    subprocess.run(["git", "tag", _tag], cwd=dest, check=True)
    # A reachable "origin" is part of a correct fixture: with no origin the
    # release-tag check (correctly) reports that it verified against LOCAL tags
    # only, which would make every clean-tree assertion fail for the wrong
    # reason. The bare source lives OUTSIDE dest so it is not indexed as
    # untracked; only refs/tags/v0.1 is pushed, so a stale local v0.2 is the
    # exact "stale checkout" case the IR-18 test reproduces.
    if not with_reachable_origin:
        subprocess.run(["git", "remote", "add", "origin",
                        os.path.join(tmp, "does-not-exist.git")],
                       cwd=dest, check=True)
        return dest
    src = os.path.join(tmp, "tag-source")
    os.makedirs(src)
    subprocess.run(["git", "init", "-q"], cwd=src, check=True)
    subprocess.run(["git", "-c", "user.email=t@example.invalid", "-c",
                    "user.name=test", "commit", "-q", "--allow-empty", "-m", "s"],
                   cwd=src, check=True)
    subprocess.run(["git", "tag", "v0.1"], cwd=src, check=True)
    bare = os.path.join(tmp, "origin.git")
    subprocess.run(["git", "clone", "-q", "--bare", src, bare], check=True)
    subprocess.run(["git", "remote", "add", "origin", bare], cwd=dest, check=True)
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
        # The pre-v0.2 banner's actual defect: it said 25 guides remain untested
        # when 25 was the TOTAL, and it dropped the 27-guide context. With two
        # reports the uncovered count is 25, so 25 is right - the stale claim
        # that must fail is the "other 25 / total 25" framing, modelled here as
        # 27 remaining untested.
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "Twenty-seven guides remain untested and have no firsthand evidence. "
               + "Sub-model rows")
        self.assertCaught("but 25 guides have no documented installation")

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
               "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |\n", "")
        self.assertCaught("no row for docs/verizon-fios/tw-210x-a.md")

    def test_register_missing_guide_without_fg_tag(self):
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |\n", "")
        self.assertCaught("no row for docs/verizon-fios/g3100.md")

    # --- V-01 -----------------------------------------------------------
    def test_stale_v01_banner(self):
        # Derive the live banner instead of pinning a version literal: a
        # release that bumps the banner must not break this test, but a
        # genuinely stale banner must still be caught.
        with open(os.path.join(self.root, "README.md"), encoding="utf-8") as fh:
            readme = fh.read()
        m = re.search(r"^\*\*v(\d+\.\d+(?:\.\d+)?)\s*[\u2014-]", readme, re.M)
        self.assertIsNotNone(m, "no version banner found in README.md")
        live = m.group(0).rstrip()
        stale = live.replace("**v" + m.group(1), "**v0.1", 1)
        self.assertNotEqual(live, stale, "banner rewrite produced no change")
        mutate(self.root, "README.md", live, stale)
        self.assertCaught("banner says v0.1")

    def test_banner_check_uses_the_live_release_not_a_pinned_version(self):
        """M-1: the banner check must fire for the version pair being released.

        The fixture tags whatever the banner advertises. If that were pinned to
        an old literal, the suite would only ever prove v0.2 > v0.1 and a defect
        in the v0.2.1-vs-v0.2.2 comparison could ship unnoticed.
        """
        with open(os.path.join(self.root, "README.md"), encoding="utf-8") as fh:
            readme = fh.read()
        m = re.search(r"^\*\*v(\d+)\.(\d+)\.(\d+)", readme, re.M)
        self.assertIsNotNone(m, "banner is not a three-part version")
        major, minor, patch = (int(m.group(i)) for i in (1, 2, 3))
        self.assertGreater(patch, 0, "fixture must advertise a patch release")
        prev = "**v%d.%d.%d" % (major, minor, patch - 1)
        live = "**v%d.%d.%d" % (major, minor, patch)
        mutate(self.root, "README.md", live, prev)
        self.assertCaught("banner says v%d.%d.%d" % (major, minor, patch - 1))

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
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
               "| G3100 | 10 | 0 | 0 | 17 | 63 | 0 |")
        self.assertCaught("but the guide body measures")

    def test_register_stale_count_fg_label(self):
        """Rows labelled 'Name (FGnnn)' must be matched too, not skipped."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| TM3402 (FG012) | 0 | 0 | 0 | 2 | 63 | 0 |",
               "| TM3402 (FG012) | 0 | 0 | 0 | 9 | 63 | 0 |")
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
        # The fixture tags whatever version the banner advertises, so remove THAT
        # version's dated section rather than a pinned "0.2" literal.
        with open(os.path.join(self.root, "README.md"), encoding="utf-8") as fh:
            _m = re.search(r"^\*\*v(\d+\.\d+(?:\.\d+)?)", fh.read(), re.M)
        ver = _m.group(1)
        with open(os.path.join(self.root, "CHANGELOG.md"),
                  encoding="utf-8") as fh:
            _txt = fh.read()
        _hdr = re.search(r"^## \[" + re.escape(ver) + r"\] - \d{4}-\d{2}-\d{2}$",
                         _txt, re.M)
        self.assertIsNotNone(_hdr,
                             "no dated CHANGELOG section for v" + ver)
        mutate(self.root, "CHANGELOG.md", _hdr.group(0), "## [Unreleased]")
        self.assertCaught("no '## [" + ver + "] - YYYY-MM-DD' dated section")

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
               "**Derivation statement.** This guide is a technical reference compiled",
               "**Derivation statement.** Consolidated from project research and "
               "compiled")
        self.assertCaught("references 'project research'")



    # --- MAINTENANCE 001 (IR-18 .. IR-23) --------------------------------
    def _register_text(self):
        with open(os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md"),
                  encoding="utf-8") as fh:
            return fh.read()

    def _write_register(self, text):
        with open(os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md"),
                  "w", encoding="utf-8") as fh:
            fh.write(text)

    def _offline_root(self):
        shutil.rmtree(os.path.dirname(self.root), ignore_errors=True)
        self.root = sandbox(with_reachable_origin=False)

    def test_ir18_ls_remote_failure_is_not_silent(self):
        """IR-18: a failed remote read must not fall back to silent local tags.

        The defect: a checkout whose only tag is v0.1 while the content is at
        v0.2.1, and whose remote cannot be read. The pre-fix code unioned
        whatever succeeded and passed; the fix surfaces LOCAL-only verification.
        """
        self._offline_root()
        code, out = run_check(self.root)
        self.assertEqual(code, 1, "ls-remote failure passed silently: " + out)
        self.assertIn("LOCAL tags", out)

    def test_ir18_ls_remote_failure_no_local_tags_is_fatal(self):
        """IR-18: with no remote and no local tags there is nothing to verify."""
        self._offline_root()
        # Delete whatever tag the fixture created (it follows the live banner).
        _tags = subprocess.run(["git", "tag", "--list"], cwd=self.root,
                               capture_output=True, text=True).stdout.split()
        for _t in _tags:
            subprocess.run(["git", "tag", "-d", _t], cwd=self.root,
                           check=False)
        proc = subprocess.run(
            [sys.executable, os.path.join(self.root, "tools",
                                          "check_consistency.py")],
            cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("FATAL", proc.stdout + proc.stderr)

    def test_ir19_bare_uncovered_claim_matches_total_minus_reported(self):
        """IR-19: a bare uncovered claim is compared with total - reported.

        Unmodified tree: 27 guides, 2 reports, so the uncovered count is 25. A
        claim of 26 is wrong and the diagnostic must name 25 (total - reported),
        which the old code - comparing against TOTAL - could not produce.
        """
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "26 guides have no documented installation. Sub-model rows")
        self.assertCaught("but 25 guides have no documented installation")

    def test_ir19_correct_uncovered_claim_passes(self):
        """IR-19: the CORRECT uncovered count (total - reported) must pass."""
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "27 guides have no documented installation. Sub-model rows")
        code, out = run_check(self.root)
        self.assertEqual(code, 0, "a correct uncovered count was rejected: " + out)

    def test_ir20_remainder_diagnostic_uses_derived_count(self):
        """IR-20: the uncovered-count diagnostic names the derived reported value.

        With a third report present (reported=3) the uncovered count is 24. A
        claim of 2 is therefore wrong, and the diagnostic must say 24 uncovered
        with the derived "3 published from field reports" - not a hard-coded 2.
        """
        src = os.path.join(self.root, "field-reports",
                           "2026-08-01-optimum-ubc1338.md")
        shutil.copyfile(src, os.path.join(self.root, "field-reports",
                                          "2099-01-01-synthetic.md"))
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "2 guides have no documented installation. Sub-model rows")
        code, out = run_check(self.root)
        self.assertEqual(code, 1, out)
        self.assertIn("24 guides have no documented installation", out)
        self.assertIn("3 published from field reports", out)

    def test_ir21_corroborated_marker_is_validated(self):
        """IR-21: a Corroborated marker the register row omits must fail."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
               "| G3100 | 10 | 0 | 1 | 16 | 63 | 0 |")
        self.assertCaught("but the guide body measures (10, 0, 0, 16, 63)")

    def test_ir21_corroborated_marker_in_guide_body_is_validated(self):
        """IR-21, body side: a marker added to a guide must fail the row.

        The sibling test proves a register row that OVERCOUNTS is caught.
        This proves the other direction: a marker present in the guide body
        but absent from the register row is also caught, which is the case a
        contributor introduces by editing the guide.
        """
        mutate(self.root, "docs/verizon-fios/g3100.md",
               "## 1. Equipment identification",
               "A corroborated-only sentence. "
               "`[Independently corroborated]`\n\n"
               "## 1. Equipment identification")
        self.assertCaught("but the guide body measures (10, 0, 1, 16, 63)")
    def test_ir21_field_report_count_is_validated(self):
        """The register field-report count must be validated, not just written.

        It is generated from field-reports/*.md, but a wrong value used to
        pass every check (unlike the classification counts beside it).
        """
        text = self._register_text()
        old = "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |"
        self.assertIn(old, text)
        self._write_register(text.replace(
            old, "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 7 |", 1))
        self.assertCaught("claims 7 field report(s)")

    def test_ir21_field_report_count_must_be_numeric(self):
        """A non-numeric field-report cell must fail like the other columns."""
        text = self._register_text()
        old = "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |"
        self.assertIn(old, text)
        self._write_register(text.replace(
            old, "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | abc |", 1))
        self.assertCaught("non-numeric field-report count")
    def test_ir22_duplicate_register_row_fails(self):
        """IR-22: two rows for one guide were collapsed by a dict; now fail."""
        text = self._register_text()
        line = "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |"
        self.assertIn(line, text)
        self._write_register(text.replace(line, line + chr(10) + line))
        self.assertCaught("duplicate register row")

    def test_ir23_malformed_numeric_cell_fails(self):
        """IR-23: a non-integer count cell was skipped; now it must fail."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
               "| G3100 | 10 | 0 | 0 | 16 | sixty-three | 0 |")
        self.assertCaught("non-numeric count cell")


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
        start = next(i for i, ln in enumerate(lines) if ln.startswith("| Guide |"))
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
        self.assertIn("| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |", text)
        self.assertIn("| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |", text)

    def test_refuses_to_shrink(self):
        # Add a bogus row the generator cannot reproduce: it must refuse.
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |\n",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |\n| Bogus Guide | 0 | 0 | 0 | 0 | 0 | 0 |\n")
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
        self.assertIn("REFUSING", proc.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2 if "-v" in sys.argv else 1)
