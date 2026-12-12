# Changelog

All notable changes to this project are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This project intends to use [Semantic Versioning](https://semver.org/spec/v2.0.0.html) for documentation releases.

---

## [Unreleased]

No unreleased changes.

---

## [0.2.2] - 2026-12-11

Maintenance cycle 001 — accuracy and community-readiness remediation. Every change below
corrects wording or a check; no new equipment guide or research is added, and neither
documented working installation's facts are altered.

#### Correction to a historical entry

- **`[0.1]` did not hold 13 full hashes, and its hash split was misstated.** The 0.1
  *Evidence state at release* entry claimed **"12 official documents inspected. 11 held and
  hashed."** Checked against the tagged v0.1 snapshot, that undercounts its own source table,
  which lists **14 documents**: 13 carry a 16-character SHA-256 prefix and 1 (GR240BG) carries
  none. Two documents the table records were not counted in the release note.
  The release note was also wrong about *kind*: it said "held and hashed", which reads as a full
  hash, and **no full 64-character SHA-256 existed anywhere in v0.1** — every value was a
  16-character prefix. The full values first appear in v0.2. So v0.1 both undercounted its
  documents and overstated the strength of the hashes it did record.
- **Historical counts and current counts are different things.** A "historical" count is what a
  given tagged snapshot actually contained (v0.1: 14 rows, 0 full / 13 prefix / 1 none; v0.2: 15
  rows, 13 full / 1 prefix / 1 none). A "current" count is what the un-tagged `sources/README.md`
  says today, and it changes when a document is re-checked. Neither is a correction of the
  other; do not read a current count back into a release note, and do not read a release note
  forward onto today's table. The 0.1 section is a historical release record and is left as
  published; this note supplies the verified state and the distinction.
-
-  ⚠ **One consequence for release notes.** The `[0.1]` *Evidence state at release*
  entry is a prose release record, not a count claim, so the prose-count checks do not
  read it; only a human can confirm it. This note and the corrected `sources/README.md`
  are the current statement of the v0.1 record.
- **`sources/README.md` now says which of the two it is.** Its introduction states that the
  table below is the CURRENT state and differs from the v0.1 snapshot. Nothing in the v0.1
  wording is retroactively corrected.

#### Fixed (accuracy)

- `ubc1338.md` — DMZ-host is now explained as **not** equivalent to bridge mode (the
  gateway keeps the public address and NATs; bridge mode removes that). Same-subnet
  public IPv4 on both WANs downgraded to *strongly suggestive, not definitive*.
- `ubc1338.md` and FR-001 — the coax-vs-IP television statement is limited to the one
  documented installation rather than asserted as a universal mechanism.
- `ubc1338.md` — removed the guarantee that removing the data gateway cannot affect voice;
  survival of a full removal is now Unresolved and must be confirmed with the ISP.
- `tw-210x-a.md` — firmware independence removed; firmware dependence is Unknown.
  Section 9 reworked: the throughput check was removed because the logged figures were
  inconsistent with the tier, so section 9 now carries the three acceptance items actually
  supported (public IPv4, internet reachability, WAN link speed), with link speed explicitly
  distinguished from throughput. (This entry previously described that edit as "item 4" of
  the acceptance list, which does not exist.) Rollback now states both a customer-side router swap and
  possible ISP re-provisioning may be involved. A non-10 GbE WAN port is recorded as
  untested, not "will negotiate lower". Manufacturer split from Supplier (manufacturer not
  established).
- `sagemcom-5260cv.md` — derivation statement names the cited sources and states none was
  inspected for the guide.
- `EQUIPMENT-INDEX.md` — FG013 category corrected to "Router (not a modem)"; FG027
  Manufacturer set to "not established" (Verizon is the supplier). Sub-model note corrected
  from "six" to four rows across FG016 and FG018.
- `README.md` — "No warranty" no longer claims no procedure has been tested; submission
  section now states GitHub issues are public on submission, before review. Corrected the
  "eleven" no-Manufacturer-confirmed count to twelve.
- `CONTRIBUTING.md` — explicit welcome for incomplete firsthand reports.
- `LICENSING.md` — CC BY 4.0 clarified as attribution, **not** share-alike.
- `sources/README.md` — introduction now states the 13 / 1-prefix / 1-none hash split and says
  explicitly that this is the CURRENT table, which differs from the v0.1 snapshot.
- `FR-001` — a public IPv4 on the router WAN is stated as consistent with bridge mode but not a
  measurement of it. Corrected: it is *not* equally consistent with a conventional DMZ host, which
  forwards to a LAN address while the gateway keeps the public address and NATs, so the router
  would not hold the public address on its own WAN. The observation remains consistent with more
  than one arrangement and does not single one out.
- `LICENSING.md` — share-alike now attaches to adaptations, not to a collection: an unmodified
  CC BY-SA work in a collection does not relicense the collection or the other works in it. The
  policy (no third-party photographs in this release) is unchanged.
- `CONTRIBUTING.md` — an incomplete firsthand report is now described as *eligible* for
  `[Community-reported]` publication after maintainer review, not guaranteed publication.
- `CHANGELOG.md` — two `[0.2]` entries described guides as coming from the internal
  compilation; reworded to "from published documentation" without altering the historical
  claim being made.

#### Fixed (tooling)

- `tools/check_consistency.py` — C2/C3 now **fail** when `git ls-remote` cannot be read and
  only local tags exist, instead of silently trusting a stale checkout (offline case emits
  an explicit warning naming local-only verification). Remainder-count messages use the
  derived reported value; duplicated register row labels fail; malformed numeric register
  rows fail instead of being skipped; Independently-corroborated markers are validated.
- `tools/check_consistency.py` — the register's **field-report** count is now validated
    against the reports that name each guide. It was generated by
    `tools/rewrite_register.py` but never checked, so a row could claim more reports than
    existed and every gate still passed. A wrong or non-numeric value now fails.
- `tools/check_consistency.py` — the root `README.md` was **never in scope** of the
    prose guide-count checks: the scope test required a path ending `/README.md`, which a
    bare `README.md` never matches. Every count claim in the front page was therefore
    unchecked. Scope corrected.
- `tools/rewrite_register.py` — emits an `Independently corroborated` column and is backed by
  the new validator check.
- **`tools/repo_model.py` — one measurement, shared.** The generator and the validator used two
  different field-report parsers: the generator looked for `**Guide:** FGnnn` markers that do not
  exist in any published report, so it measured **zero** reports while the validator measured two.
  The generator also preserved the field-report value already in the register, so a stale or wrong
  number survived regeneration. Both tools now import `tools/repo_model.py`, which resolves each
  report's `Related guide` link through the equipment index to an FG number, de-duplicates
  repeated links inside one report, and returns the two counts separately: `total_reports` (report
  files) and `covered_guides` (distinct guides with at least one report). The generator
  recomputes every column on every run; nothing is preserved.
- **Distinct-cover semantics.** Every count that means "guides with a documented installation" now
  uses `covered_guides`. A second report for a guide already covered raises `total_reports` and
  covers no new guide, so it no longer changes the expected uncovered-guide count. The check that
  previously accepted *any* bare "N guides" figure that equalled the total now compares an
  uncovered claim only with `total - covered_guides`, while an "All N guides" total claim is still
  compared with the total — the two claims are checked as two different claims.
- **One register row per FG.** The register is now required to be a 1:1 bijection with the numbered
  guides: a missing row, an orphaned row naming an FG with no guide (e.g. FG999), a row whose label
  cannot be resolved to exactly one guide, and two rows for the same guide under *different* labels
  all fail. Rows are matched by FG tag, or by a label equal to the guide's filename stem or its H1
  heading — never by resemblance.
- **Complete register schema.** The five evidence-classification columns and the field-report
  column are required, in order. Deleting an entire column used to pass; it now fails naming the
  missing column.
- `tools/test_validators.py` — regression tests added for each of the above, including a test that
  the generator and the validator agree on the same numbers, and that regeneration is
  byte-identical on a correct tree. The uncovered-count test now inserts the *correct* uncovered
  figure (25) and asserts it passes, with 26 and 27 both failing; the release-version test takes
  its expected version from a constant in the test module instead of reading it back out of the
  README it mutates.

---

## [0.2.1] - 2026-12-11

Documentation and validation improvements. No guide content changed: every
technical claim, classification marker and evidence caveat is as published in
0.2.

#### Fixed

- **Verification decision flowchart** (`VERIFICATION-STANDARDS.md` section 7) had
  no path for firsthand-but-incomplete evidence, contradicting the paragraph
  added to section 4. The fork now routes such evidence to Community-reported.
- **`ubc1338.md` section 6.2** described an unbridged gateway as holding the
  public address "privately", which is not what an unbridged gateway does.
  Corrected: it holds the public address on its own WAN and NATs the router.
- **`g3100.md`** marked the coax WAN fact Manufacturer-confirmed in the table and
  Community-reported in adjacent prose. Both now Manufacturer-confirmed, from
  the inspected section 14 source.
- **`ubc1338.md` section 4** voice and television rows now state that voice ran on
  a separate eMTA and that coax video does not traverse the gateway, so neither
  row reads as the gateway's own path having survived.
- **Two malformed table rows**: `cr1000b.md` section 14 and `altice-one.md`
  section 1 had cells missing from their rows.
- **Stale version banners and guide counts** across `README.md`,
  `docs/EQUIPMENT-INDEX.md` and the directory READMEs, including three
  different guide counts stated in `EQUIPMENT-INDEX.md` alone.
- **Unresolved register regenerated**: all 27 guides now have a row, with the
  FG026/FG027 field-report counts preserved. The generator previously covered
  15 of 27 guides and would have deleted 12 rows if run.
- **Issue templates** referenced five GitHub labels that do not exist; the
  `labels:` lines were removed rather than remapping to an unrelated label.
- **17 guides** (and the unresolved register) referenced prior research material that a
  public reader cannot see;
  reworded to "underlying research". No citation was invented and no claim
  changed meaning.

#### Added

- **`tools/check_consistency.py`** - seven checks the three existing validators
  could not perform: markdown table shapes, CHANGELOG-vs-release-tag alignment,
  stale version banners, prose guide counts, register coverage and per-guide
  marker counts, guide enumeration, and private-string leakage.
- **`tools/test_validators.py`** - 21 regression tests, each reproducing a real
  defect found in the 2026-12-11 audit.

#### Changed (tooling)

- **`tools/rewrite_register.py`** now enumerates every guide under `docs/`
  rather than a curated list, preserves field-report counts, and refuses to
  shrink the register.


---

## [0.2] - 2026-12-11

**Second release: the first firsthand procedures, and the first guides published from field
reports rather than from published documentation.** 27 field guides. Two procedures have been
performed on real installations; none yet meets the Field-verified bar, because hardware
revision and firmware were not recorded in either case.

#### Added (publication)

- **FG027 - Verizon Fios TW-210X-A ONT.** Direct ONT-to-router Ethernet: no bridge
  mode, no VLAN tagging, no MAC cloning. Published as `[Community-reported]`: a
  single installation, and ONT hardware revision and firmware were not recorded,
  so the field-verified bar in `VERIFICATION-STANDARDS.md` section 2 is not met.
- **Field report FR-002.** Sanitized standalone installation record for the same work.
- `docs/EQUIPMENT-INDEX.md` - FG027 row; guide count 26 to 27.
- `README.md` and `docs/verizon-fios/README.md` - guide counts, Fios table row.
- `field-reports/README.md` - FR-002 listed.
- **FG026 - Ubee UBC1338 cable gateway.** First equipment guide in this repository built from
  a firsthand field installation rather than from published documentation. Records Optimum enabling
  bridge mode remotely by telephone support, with no manual gateway reboot required. Published
  as `[Community-reported]`: a single installation, and the gateway hardware revision and
  firmware were not recorded, so the field-verified bar in `VERIFICATION-STANDARDS.md` section 2 is
  not met. Also documents voice terminating on a separate eMTA and coax-fed television
  surviving the change.
- **Field report FR-001.** Sanitized standalone installation record for the same work.
- `docs/EQUIPMENT-INDEX.md` - FG026 row; guide count 25 to 26.
- `docs/optimum-cablevision/README.md` - guide count 15 to 16; the statement that no guide
  describes a working bridge-mode procedure is now qualified rather than absolute.
- `docs/optimum-cablevision/gateway-6.md` - cross-reference to the UBC1338 guide.

#### Added (foundation)

- **One source table.** All fifteen inspected documents in a single table in
  [`sources/README.md`](sources/README.md), each with its full SHA-256 where held. The count is
  reconciled against the table: 15 inspected, 13 with a full SHA-256, 1 with a prefix
  only (GR140DG), 1 text-only (GR240BG).
- **Verified source links.** A link is listed only where it was re-downloaded and its SHA-256
  compared with the recorded value; thirteen documents have a full value, GR140DG has a
  16-character prefix only, and GR240BG has none.
- **Participation without Git.** `README.md` has a "How to submit something in plain English"
  section with direct links to each issue form and to Discussions, so a field report can be
  submitted from a browser with a free GitHub account.
- **README introduction rewritten** for technicians, AV and system integrators, and experienced
  homeowners, with "How to read a guide" and the preliminary-research warning kept in place at
  the top.

- **Repository foundation.** Structure: `docs/`, `field-reports/`, `equipment-images/`, `sources/`
- `README.md` — Long Island / Verizon Fios + Optimum scope statement, evidence classification summary, independence statement
- `VERIFICATION-STANDARDS.md` — the five evidence classifications, movement rules, redaction standard
- `CONTRIBUTING.md` — contribution workflow, absolute redaction rule, image policy
- `CODE_OF_CONDUCT.md`
- `LICENSE` — **CC BY 4.0**, full official text
- `LICENSING.md` — licensing policy; records the decision to exclude third-party photography from the initial release
- Issue templates: verified field installation, equipment identification, technical correction, new workaround, **equipment request**
- Pull request template with **contributor licensing and ownership declaration** and credential checklist
- `.gitignore`

#### Changed

- Scope narrowed explicitly to Verizon Fios and Optimum, Long Island emphasis
- Equipment request template replaces the earlier new-ISP-or-equipment template; ISP scope expansion is no longer a contributor-initiated route

#### Notes (foundation)

- **No third-party photographs are included.** Licensing conflict with CC BY-SA material is recorded and deferred, not resolved.

---

## [0.1] - 2026-12-06

**First release. Preliminary research, not a procedure manual.** This is a documentation
release, not a software release: 25 field guides, and no field verification of any kind.

#### Contents

- **25 field guides**, FG001-FG025 — 10 for Verizon Fios (6 routers, 4 television) and 15 for
  Optimum (3 cable modems, 7 cable gateways, 3 fiber gateways, 2 television / combined units).
  Every guide is linked from [`README.md`](README.md) and listed in
  [`docs/EQUIPMENT-INDEX.md`](docs/EQUIPMENT-INDEX.md).
- **The five-classification evidence model** — Manufacturer-confirmed, Field-verified,
  Independently corroborated, Community-reported, Unresolved. Exactly five; the former
  qualified form was withdrawn in the consolidation pass. Defined in
  [`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md).
- **The unresolved register**, [`docs/UNRESOLVED-REGISTER.md`](docs/UNRESOLVED-REGISTER.md):
  per-guide marker counts and the cross-cutting unknowns, starting with U1 (true WAN bridge
  mode) and the questions that follow from it.
- **Source provenance**, [`sources/README.md`](sources/README.md): every inspected document with
  publisher, printed revision or date, and a SHA-256 hash of the copy that was read.

#### Evidence state at release

- **15 official documents inspected.** 13 held and hashed with their full 64-character
  SHA-256. 1 — the Altice Labs GR240BG manual, Document Version 4.1-6 — was obtained as a text
  extraction only, so no PDF is held and no hash could be recorded. `sources/README.md` states
  this explicitly as a deliberate exception, lists the documents in a single table, and gives a
  re-checked source link only where the link resolves to that document.
- **Zero field reports received.** No guide carries a `[Field-verified]` claim, and no guide
  carries an `[Independently corroborated]` claim. Every procedure in this repository is tested
  against nothing at all.
- **Manufacturer-confirmed claims are hardware and interface facts only**, and appear in 15 of
  the 25 guides: FG001-FG008, FG010, FG011, FG020, FG021, FG022, FG023 and FG024. The other
  ten carry none: FG009, FG012-FG019 and FG025. Of the guides that carry none, FG012-FG018
  rest on named-but-unopened documents and are Community-reported or Unresolved throughout.
  FG019 (retired Cablevision equipment) and FG025 (no Optimum document exists) also carry
  none, for the reasons given in their sections 14. FG024
  (Gateway 6) carries Manufacturer-confirmed hardware facts from Optimum's own Extender 6
  install page, but its central question — what hardware the box is — remains open.
- **FG007 (legacy Fios television) and FG019 (legacy Cablevision television)** document retired
  equipment and contain no bypass procedure at all. They are reference material, not
  instructions.
- **Nothing in `docs/general/` is published.** Cross-ISP material is deferred until at least
  two guides have field verification.

#### What is documented versus unresolved

**Documented:** manufacturer-stated hardware and interface facts for the six Fios routers, for
several television units, and for the TM1602G, GR140DG, GR240BG, Gateway 5 and Gateway 6; each
device's role in a residential installation; which settings each device exposes, where a document
names them.

**Unresolved:** every behavior claim and every procedure. Specifically — whether any ISP router
supports a true WAN bridge that passes the public address (U1); whether DHCP-server changes
survive a reboot, power loss or firmware update (U2); which firmware versions are in play on any
device (U3); how to identify a hardware revision from the label (U4); what happens to television
service under a changed topology (U5); telephone and voice dependencies (U6); and, for the
Optimum fiber gateways, which port is the handoff and at what rate, where community reports
conflict.

#### What a reader should not assume

Do **not** assume:

- that any bypass procedure in this repository works — not one has been run against a real
  installation;
- that a described menu path exists on the device in front of you — firmware and hardware
  revision vary, and almost none of that variation is attributed;
- that a described step is safe or reversible — a wrong DHCP or bridge setting can lock a reader
  out of their own router or drop telephone and television service;
- that "Gateway 5", "Gateway 6" or "Fiber Gateway 6 Max" name a specific model — the first is
  Optimum marketing language, and the others are designations whose hardware no retrieved
  document identifies;
- that a missing guide is an oversight — coverage follows what the project has researched, not
  everything either provider has ever issued.

#### Added in 0.1

- `README.md` rewritten as a front door: a status and safety banner, a plain-language
  description of the repository, links to all 25 guides grouped by provider and equipment type,
  the five-classification table, and navigation to the equipment index, the research register and
  the contribution rules.

#### Notes for 0.1

- No third-party photographs are included. The licensing conflict recorded in
  [`LICENSING.md`](LICENSING.md) remains deferred, not resolved.

---

## Format

| Section | Use for |
|---|---|
| **Added** | New guides, sections, templates |
| **Changed** | Substantive revisions to existing content |
| **Deprecated** | Content being phased out |
| **Removed** | Content deleted |
| **Fixed** | Corrections to inaccurate content |
| **Security** | Anything affecting the redaction standard |

Every entry that corrects a technical claim should name the guide and the classification change.

### Consolidation pass — 2026-12-06

- Added `docs/verizon-fios/cr1000b.md`, `g3100.md`, `g1100.md`, `mi424wr.md`,
  `westell-9100em.md` — conversions of field guides FG002–FG006. Not field-certified;
  every field-verification count is 0.
- Added `docs/EQUIPMENT-INDEX.md` — consolidated index of all 25 planned guides, with
  eight converted and seventeen marked not converted.
- Updated `docs/verizon-fios/README.md` to list the six published Fios guides.
- `tools/validate_guides.py` now skips `EQUIPMENT-INDEX.md`, which is an index rather
  than a field guide and has no evidence-classification section.

