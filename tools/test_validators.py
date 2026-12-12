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
sys.path.insert(0, os.path.join(REPO, "tools"))
import repo_model
CHECK = os.path.join(REPO, "tools", "check_consistency.py")

# The release version this tree is supposed to be. An INDEPENDENT reference for
# every version assertion: the fixtures are tagged with it, and the banner tests
# compare the README banner against IT rather than against the README itself.
# Bump this when the release is bumped; a stale or wrong banner then fails here
# instead of silently moving the expectation with it.
EXPECTED_RELEASE_VERSION = "0.2.2"
assert re.fullmatch(r"\d+\.\d+\.\d+", EXPECTED_RELEASE_VERSION), \
    "EXPECTED_RELEASE_VERSION must be a three-part version literal"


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
    # Tag the sandbox with the EXPECTED release version, supplied independently
    # of the files under test (EXPECTED_RELEASE_VERSION below), never read back
    # out of README.md. Reading it from the banner would let a wrong banner move
    # its own expectation, which is the defect this suite exists to catch.
    subprocess.run(["git", "tag", "v" + EXPECTED_RELEASE_VERSION], cwd=dest,
                   check=True)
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

    def write_report(self, name, *guide_paths):
        """Write a synthetic field report whose `Related guide` link(s) point at
        the given docs-relative guide paths. One link per path, in order."""
        body = ["# Synthetic field report", "", "## Related guide", ""]
        for g in guide_paths:
            body.append("[`docs/%s`](../docs/%s)" % (g, g))
        body.append("")
        with open(os.path.join(self.root, "field-reports", name), "w",
                  encoding="utf-8") as fh:
            fh.write("\n".join(body))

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

    def test_banner_matches_the_independently_supplied_release_version(self):
        """T6: the banner is checked against EXPECTED_RELEASE_VERSION, not
        against a version read back out of the banner itself.

        A test that derives its expected version from README.md cannot catch a
        wrong banner: it mutates the very file it took the expectation from, so
        a v0.2.1 banner on a v0.2.2 release silently moves the expectation to
        v0.2.1 and passes. Here the fixture is tagged v0.2.2 from the module
        constant and the banner is moved to an OLDER independent version; the
        check must fire, and the diagnostic must name the constant's version as
        the newest release.
        """
        live = "**v" + EXPECTED_RELEASE_VERSION
        # An older, independently written literal - not derived from live.
        stale_version = "0.2.0"
        self.assertNotEqual(EXPECTED_RELEASE_VERSION, stale_version)
        mutate(self.root, "README.md", live, "**v" + stale_version)
        self.assertCaught("banner says v" + stale_version)

    def test_banner_agreeing_with_the_constant_passes(self):
        """T6, other direction: the expected banner must be accepted."""
        code, out = run_check(self.root)
        self.assertEqual(code, 0, out)
        with open(os.path.join(self.root, 'README.md'), encoding='utf-8') as fh:
            readme = fh.read()
        self.assertIn("**v" + EXPECTED_RELEASE_VERSION, readme,
                      "README banner does not agree with EXPECTED_RELEASE_VERSION "
                      + EXPECTED_RELEASE_VERSION)

    def test_new_field_report_for_a_new_guide_moves_expected_counts(self):
        """T1/T2: a report covering a NEW guide shifts the covered count.

        A synthetic report whose `Related guide` link points at FG001 (not yet
        covered) raises covered_guides from 2 to 3. Every derived count that
        means 'guides covered' must move with it: the index's 'Published (2)'
        becomes wrong, and the register row for FG001 must claim the report.
        If counts were hard-coded or preserved, none of this would fire.
        """
        self.write_report("2099-01-01-synthetic.md", "verizon-fios/cr1000a.md")
        code, out = run_check(self.root)
        self.assertEqual(code, 1, out)
        # The new guide is covered, so the register and the index's derived
        # counts are stale and must be reported.
        self.assertIn("1 published report(s) name FG001", out)
        self.assertIn("'Published (2)' but 3 distinct guides are covered", out)

    def test_second_report_for_a_covered_guide_does_not_move_counts(self):
        """T1: a second report for FG026 covers no NEW guide.

        total_reports rises from 2 to 3 but covered_guides stays 2, so the
        README claim (25 uncovered) is still correct and must PASS. The register
        row for FG026 legitimately moves from 1 to 2 reports. This is the
        regression that two reports for one guide used to change the expected
        uncovered-guide count.
        """
        text = self._register_text()
        self._write_register(text.replace(
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |",
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 2 |", 1))
        src = os.path.join(self.root, "field-reports",
                           "2026-08-01-optimum-ubc1338.md")
        shutil.copyfile(src, os.path.join(self.root, "field-reports",
                                          "2099-02-01-second-ubc1338.md"))
        code, out = run_check(self.root)
        self.assertEqual(code, 0,
                         "a second report for an already-covered guide must not "
                         "change the covered-guide count:\\n" + out)

    def test_generator_and_validator_agree_on_the_numbers(self):
        """T2: one parser, so the generator cannot measure zero reports.

        The generator's field-report column is recomputed from
        tools/repo_model.py on every run. Regenerate and the register must then
        pass the validator with no FAIL, and the FG026/FG027 rows must carry 1
        report each while 25 other rows carry 0.
        """
        proc = subprocess.run(
            [sys.executable, os.path.join(self.root, "tools", "rewrite_register.py")],
            cwd=self.root, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("2 report(s), 2 distinct guide(s) covered", proc.stdout)
        code, out = run_check(self.root)
        self.assertEqual(code, 0, "generator output fails the validator:\\n" + out)
        text = self._register_text()
        self.assertIn("| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |", text)
        self.assertIn("| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |", text)
        # Distinct-cover semantics: 2 report files, 2 distinct guides. The two
        # numbers are reported separately and must not be conflated.
        self.assertIn("2 report(s), 2 distinct guide(s) covered", proc.stdout)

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
        self.assertCaught("distinct guides are covered by a field report")

    def test_uncovered_claim_wrapped_across_lines_is_checked(self):
        """A count claim that wraps across lines must still be evaluated.

        The front-page banner reads "... 25 of the 27 guides have no" / "documented
        installation ..." across two physical lines. Line-scoped evaluation made
        every wrapped claim invisible, and an injected 27-of-27 passed clean.
        """
        mutate(self.root, "README.md",
               "25 of the 27 guides have no",
               "27 of the 27 guides have no")
        self.assertCaught("27 of the 27 guides")

    def test_uncovered_claim_wrapped_correct_value_passes(self):
        """The same wrapped claim with the CORRECT figure must still pass."""
        mutate(self.root, "README.md",
               "25 of the 27 guides have no",
               "25 of the 27 guides have no")
        code, out = run_check(self.root)
        self.assertEqual(code, 0, out)

    def test_contiguous_bullets_are_each_checked(self):
        """Consecutive list items are not blank-line separated.

        Joining them into one paragraph hid every bullet after the first from
        the ^-anchored status checks: 'Published (3).' passed clean.
        """
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "**Published (2).**", "**Published (3).**")
        self.assertCaught("but 2 distinct guides are covered")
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
    def _add_corroborated_marker(self, relpath, anchor, row_old, row_new):
        """Plant a corroborated marker in a guide BODY and update its register
        row. Placed at section 2.1 - never in a legend table (a legend row is
        excluded from the measurement by design) and never in the preamble
        (which is reported separately).
        """
        p = os.path.join(self.root, *relpath.split("/"))
        text = repo_model.read(p)
        self.assertIn(anchor, text)
        marker = "A corroborated sentence. `[Independently corroborated]`"
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text.replace(anchor, anchor + "\n\n" + marker, 1))
        reg = os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md")
        with open(reg, encoding="utf-8") as fh:
            rtext = fh.read()
        self.assertIn(row_old, rtext)
        with open(reg, "w", encoding="utf-8") as fh:
            fh.write(rtext.replace(row_old, row_new, 1))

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
        """T5: the CORRECT uncovered count (total - covered) must pass.

        27 guides, 2 covered -> 25 uncovered. The old fixture inserted 27 (the
        TOTAL) here and asserted exit 0, locking in the exact confusion the
        check exists to prevent. The correct claim is 25.
        """
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "25 guides have no documented installation. Sub-model rows")
        code, out = run_check(self.root)
        self.assertEqual(code, 0, "a correct uncovered count was rejected: " + out)

    def test_ir19_total_claim_as_uncovered_fails(self):
        """T5: 27 guides "have no documented installation" must FAIL."""
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "27 guides have no documented installation. Sub-model rows")
        self.assertCaught("but 25 guides have no documented installation")

    def test_ir19_wrong_total_claim_fails(self):
        """T5: a TOTAL claim of 27 guides is correct and must still pass.

        The uncovered check must not swallow the total claim: "27 guides"
        stated as a total ("That is 27 guides") is right, while "27 guides
        have no documented installation" is wrong. Both are exercised here.
        """
        # The unmodified README already says "That is 27 guides:" as a total.
        code, out = run_check(self.root)
        self.assertEqual(code, 0, out)
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 26 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows")
        self.assertCaught("'26 guides' but 25 guides have no documented installation")

    def test_ir20_remainder_diagnostic_uses_derived_count(self):
        """IR-20: the uncovered-count diagnostic names the derived covered value.

        A third report for a NEW guide (FG001) makes covered_guides=3, so the
        uncovered count is 24. A claim of 2 is wrong, and the diagnostic must
        name 24 uncovered with the derived "3 distinct guide(s) covered", not
        a hard-coded 2.
        """
        self.write_report("2099-01-01-synthetic.md", "verizon-fios/cr1000a.md")
        mutate(self.root, "README.md",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows",
               "That is 27 guides: 11 Verizon Fios and 16 Optimum. "
               + "2 guides have no documented installation. Sub-model rows")
        code, out = run_check(self.root)
        self.assertEqual(code, 1, out)
        self.assertIn("24 guides have no documented installation", out)
        self.assertIn("3 distinct guide(s) covered by a field report", out)

    def test_ir21_corroborated_marker_is_validated(self):
        """IR-21: a Corroborated count the guide body does not support must fail."""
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
        self._add_corroborated_marker(
            "docs/verizon-fios/g3100.md", "## 2. Hardware revisions",
            "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
            "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |")
        # The row is still the un-corroborated one: the body now has 1.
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

    def test_corroborated_marker_in_body_with_matching_row_passes(self):
        """IR-21, control: a corroborated marker WITH its row count passes.

        Proves the failure next door is the count mismatch, not the marker.
        """
        self._add_corroborated_marker(
            "docs/verizon-fios/g3100.md", "## 2. Hardware revisions",
            "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
            "| G3100 | 10 | 0 | 1 | 16 | 63 | 0 |")
        code, out = run_check(self.root)
        self.assertEqual(code, 0, out)

    def test_ir23_malformed_numeric_cell_fails(self):
        """IR-23: a non-integer count cell was skipped; now it must fail."""
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |",
               "| G3100 | 10 | 0 | 0 | 16 | sixty-three | 0 |")
        self.assertCaught("non-numeric count cell")

    # --- MAINTENANCE 001 ROUND 2 (T1..T6, D-findings) --------------------
    def test_unresolved_field_report_link_fails(self):
        """A report whose Related-guide link matches no numbered guide fails.

        Otherwise it would be silently uncounted and the covered-guide count
        would be wrong with nobody noticing.
        """
        self.write_report("2099-04-01-bad-link.md", "verizon-fios/no-such-guide.md")
        self.assertCaught("no Related-guide link resolves to a numbered guide")

    def test_second_report_for_one_guide_counts_once_for_that_guide(self):
        """T2: one report linking the same guide twice counts the guide once.

        Correct register row is 2 reports for FG026 (two report files), while the
        covered-guide count is unchanged: two guides, not three. If repeated
        links inside one report were counted per link, FG026 would claim 3 and
        covered_guides would inflate.
        """
        self._write_register(self._register_text().replace(
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |",
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 2 |", 1))
        # Second report for the SAME guide, linking it TWICE.
        self.write_report("2099-03-01-ubc1338-again.md",
                          "optimum-cablevision/ubc1338.md",
                          "optimum-cablevision/ubc1338.md")
        code, out = run_check(self.root)
        self.assertEqual(code, 0,
                         "a repeated link inside one report must count once:\n" + out)
        # And the over-count must be caught: a row claiming 3 fails.
        self._write_register(self._register_text().replace(
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 2 |",
            "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 3 |", 1))
        self.assertCaught("claims 3 field report(s) but 2 published report(s)")

    def test_orphan_register_row_for_unknown_fg_fails(self):
        """T3: a row naming FG999, which has no guide, must fail."""
        text = self._register_text()
        line = "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |"
        self.assertIn(line, text)
        self._write_register(text.replace(
            line, line + "\n| Invented Device (FG999) | 0 | 0 | 0 | 0 | 0 | 0 |", 1))
        self.assertCaught("FG999, which has no guide")

    def test_duplicate_row_same_fg_different_label_fails(self):
        """T3: a second FG026 row under a different label must fail."""
        text = self._register_text()
        line = "| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |"
        self.assertIn(line, text)
        self._write_register(text.replace(
            line, line + "\n| Some Other UBC1338 Name (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |",
            1))
        self.assertCaught("duplicate register row")

    def test_ambiguous_unlabelled_row_fails(self):
        """T3: a row whose label resolves to no guide is ambiguous."""
        text = self._register_text()
        line = "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |"
        self.assertIn(line, text)
        self._write_register(text.replace(
            line, line + "\n| Totally Unrelated Label | 0 | 0 | 0 | 0 | 0 | 0 |", 1))
        self.assertCaught("is ambiguous")

    def test_missing_full_guide_row_fails(self):
        """T3: a guide with no row at all must fail."""
        text = self._register_text()
        line = "| CR1000A | 9 | 0 | 0 | 19 | 46 | 0 |"
        self.assertIn(line, text)
        self._write_register(text.replace(line + "\n", "", 1))
        self.assertCaught("no row for docs/verizon-fios/cr1000a.md")

    def test_missing_field_report_column_fails(self):
        """T4: deleting the whole field-report column must fail."""
        lines = self._register_text().splitlines()
        out = []
        for ln in lines:
            if ln.startswith("| ") and ln.count("|") >= 8:
                cells = ln.strip().strip("|").split("|")
                if cells[0].strip() == "Guide":
                    out.append("|" + "|".join(cells[:-1]) + "|")
                    continue
                if set(cells[0].strip()) <= set("-: "):
                    out.append("|" + "|".join(cells[:-1]) + "|")
                    continue
                out.append("|" + "|".join(cells[:-1]) + "|")
                continue
            out.append(ln)
        self._write_register("\n".join(out) + "\n")
        self.assertCaught("missing required column(s) ['Field reports']")

    def test_missing_corroborated_column_fails(self):
        """T4: deleting the Independently-corroborated column must fail."""
        lines = self._register_text().splitlines()
        out = []
        for ln in lines:
            if ln.startswith("| ") and ln.count("|") >= 8:
                cells = ln.strip().strip("|").split("|")
                del cells[3]
                out.append("|" + "|".join(cells) + "|")
                continue
            out.append(ln)
        self._write_register("\n".join(out) + "\n")
        self.assertCaught("missing required column(s) ['Independently corroborated']")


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
        # Delete a guide: its row would disappear with it. The generator must
        # refuse rather than silently write a shorter table.
        os.unlink(os.path.join(self.root, "docs", "verizon-fios", "g1100.md"))
        mutate(self.root, "docs/EQUIPMENT-INDEX.md",
               "| FG004 | Verizon | [Quantum Gateway G1100](verizon-fios/g1100.md) "
               "| `docs/verizon-fios/g1100.md` | Verizon Fios | Router | converted |\n",
               "")
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
        self.assertIn("REFUSING", proc.stderr)

    def test_wrong_field_report_value_is_recalculated_not_preserved(self):
        """T2: a stale register value must not survive regeneration.

        The pre-fix generator preserved the field-report cell it found in the
        register, so a wrong value survived regeneration. It now recomputes
        the cell from the reports. The value used here (2 for FG027, which has
        one report) is wrong but plausible, so a preserved cell would pass.
        """
        mutate(self.root, "docs/UNRESOLVED-REGISTER.md",
               "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |",
               "| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 2 |")
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        with open(os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md"),
                  encoding="utf-8") as fh:
            text = fh.read()
        self.assertIn("| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |", text)

    def test_regeneration_is_byte_identical_on_a_correct_tree(self):
        """Regenerating twice on a correct tree changes nothing either time."""
        reg = os.path.join(self.root, "docs", "UNRESOLVED-REGISTER.md")
        with open(reg, "rb") as fh:
            before = fh.read()
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        with open(reg, "rb") as fh:
            first = fh.read()
        proc = self.run_generator()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        with open(reg, "rb") as fh:
            second = fh.read()
        self.assertEqual(before, first, "generator changed a correct register")
        self.assertEqual(first, second, "second run was not byte-identical")


if __name__ == "__main__":
    unittest.main(verbosity=2 if "-v" in sys.argv else 1)
