# Legacy Fios Television Equipment (Motorola QIP and Cisco set-top families)

**Equipment:** Motorola QIP2500 / QIP2708 / QIP6200 / QIP6416 / QIP7100 / QIP7216 / QIP7232
and Cisco CHS335 / CHS435 set-top families, plus Motorola DCT700 digital adapters and CableCARDs
**Service:** Verizon Fios
**Guide version:** 0.2.0
**Last updated:** 2026-12-06

## Summary

This guide covers the retired Fios television set-top family: Motorola QIP-series SD and HD
set-tops and DVRs, Cisco CHS-series HD set-tops and DVRs, and the digital adapters and
CableCARDs that accompanied them. The source does not describe a router bypass for these
units. Its position is the opposite: **this equipment is retired and must be replaced
before any network change is considered**.

The strongest evidence in this guide is Verizon's own migration and retirement statements.
What the source does not provide is a usable per-model technical description: the model list
is a role table with no ports, no MoCA generation, and no per-model behavior. Every technical
detail below that goes beyond the role table is therefore thin, and most of the guide is
unresolved or, for the model inventory, community-reported.

**Do not use this guide to plan a MoCA retrofit that keeps retired boxes working.** The
source is explicit that this is not a path back to service.

This summary states each of those points again in section 4, section 5, section 6 and
section 11, where it carries its marker; the summary itself carries none.

---

## Evidence classification markers

Every claim in this guide ends with one of the following five markers. They are
defined in [`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md).

Marker density rule: put a marker on the smallest unit that carries a fact — a table
cell, a bullet, or a clause stating its own fact. A parent bullet's marker does not
cover a sub-bullet, a table row, or a continuation line.

| Marker name | Meaning | Source required |
|---|---|---|
| `[Manufacturer-confirmed]` | see VERIFICATION-STANDARDS.md §1 | see §14 |
| `[Field-verified]` | see VERIFICATION-STANDARDS.md §2 | see §14 |
| `[Independently corroborated]` | see VERIFICATION-STANDARDS.md §3 | see §14 |
| `[Community-reported]` | see VERIFICATION-STANDARDS.md §4 | see §14 |
| `[Unresolved]` | see VERIFICATION-STANDARDS.md §5 | see §12 |

**A bibliographic entry is not a source.** Confirming a claim requires an identifiable
official document that was actually opened; naming a document, or recording its title and
pages from earlier research, does not count. Each guide's section 14 states which
documents were inspected and which were only identified.

When in doubt, choose the weaker classification.

---

## 1. Equipment identification

The source identifies these models by family and historical role only. It does not give
model-by-model port lists, MoCA generation, or front/back panel detail.

| Model / family | Historical role | Technical detail in the source | Classification |
|---|---|---|---|
| Motorola QIP2500 | SD set-top | Role only | [Community-reported] |
| Motorola QIP2708 | SD DVR | Role only | [Community-reported] |
| Motorola QIP6200 / QIP7100 P1, P2 | HD set-top | Role only; the P1/P2 suffix distinction is named but not explained | [Community-reported] |
| Motorola QIP6416 / QIP7216 / QIP7232-P2 | HD DVR; multiroom capability varies by model | Role only; which models offer multiroom is not stated | [Community-reported] |
| Cisco CHS335 / CHS435 | HD set-top / HD DVR | Role only; the source does not say which of the two is the DVR | [Community-reported] |
| Motorola DCT700 / CableCARD | Digital adapter / conditional access device | Role only | [Community-reported] |

**Model not documented.** Every row above is a role from a community equipment inventory
(source 4). No manufacturer manual for any individual model was retrieved for this guide, so
no port count, link rate, or MoCA version appears here: inventing plausible specifications is
the failure mode this guide is written to avoid. [Unresolved]

**Model named but not described.** The QIP7000 is named only in the context of its historical
network architecture (section 3). It has no role row in the source's model table, and this
guide does not assign it one. [Unresolved]

**Identification caution.** Record the exact label, suffix, and serial number on site. The
P1, P2, and -P2 suffixes are different hardware designations, and the source does not
explain what changes between them. [Community-reported]

**Boundary condition.** ARRIS VMS1100 and IPC1100 are a separate generation and are **not**
covered by this retirement classification; see [`vms1100-ipc1100.md`](vms1100-ipc1100.md).
[Unresolved] — the boundary follows from the model designations; no retrieved document
states it.

---

## 2. Hardware revisions

The source does not enumerate hardware revisions for any model in this family.

| Item | Status | Classification |
|---|---|---|
| Revision list per model | Not documented | [Unresolved] |
| What P1 / P2 / -P2 changes | Not documented | [Unresolved] |
| Revision-dependent behavior | Not documented | [Unresolved] |

Record the revision from the unit label during any inventory, even though no
revision-specific behavior is documented here. [Unresolved]

---

## 3. Firmware considerations

- Firmware versions for this family: not stated in the source [Unresolved]
- The QIP7000 series used hybrid QAM/IP video with embedded MoCA [Manufacturer-confirmed] — the series title ("Hybrid QAM/IP HD Set-top Terminal") and the Whole Home IP video/MoCA topology appear in the Motorola QIP7000 (P2) Series Installation Manual, 574702-001 a, which was opened for this revision (source 3)
- Coax connected the ONT, the broadband router, and the set-tops through the distribution network [Manufacturer-confirmed] — same manual, embedded-MoCA ONT and home-router connection sections
- Ethernet and USB availability depended on application settings [Unresolved] — the inspected manual does not state this portability; it is behavior and stays unresolved
- Whether any of that architecture description still holds on currently deployed units: not established [Unresolved]

The source labels interfaces "manufacturer-documented" on the strength of the QIP7000 P2
manual. Because the manual was retrieved and inspected, the architecture statement stands as a
hardware fact and the settings-dependent behavior does not.

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | Not provided by this family; set-tops are not modems or routers | [Unresolved] |
| Television | **Retired.** Cisco set-tops ceased video delivery around August 23, 2024; Motorola boxes around April 15, 2025 | [Community-reported] |
| Digital adapters / CableCARD | Also require replacement | [Community-reported] |
| Telephone | Not provided by this family | [Unresolved] |

**The retirement notice is family-level.** The source states that the notice applies to the
Motorola and Cisco families, and that the specific account and replacement entitlement must be
confirmed with Verizon. The entitlement per account is not established here. [Unresolved]

**Migration before bypass.** Verizon states this equipment must be migrated before a bypass
is considered. The source does not describe any bypass procedure for a site still running
retired boxes. [Community-reported]

---

## 5. Supported network topologies

The source describes one architecture, and it is historical — not a topology to implement.

**Topology A — Historical QAM/IP distribution (reference only)**

```
Fios ONT ─ copper coax ─→ coax distribution ─→ QIP series set-tops
                                    │
                                    └─→ broadband router (MoCA)
```

This is the arrangement the source attributes to the QIP7000 series generation.
[Manufacturer-confirmed] — architecture from the historical manual (source 3), opened for this revision.

**Topology B — Any third-party routing with legacy boxes**

Not described. The source offers no topology that retains retired boxes behind a replacement
router, and warns that a MoCA retrofit is not a route back to service. A site still on
retired boxes must be migrated first; what happens to those boxes after a topology change is
**not established**. Do not read this guide as implying that television keeps working.
[Unresolved]

---

## 6. Bridge mode and router bypass procedures

**This guide contains no bridge mode or bypass procedure, by design.** The source's migration
workflow runs in the opposite direction — replace the equipment, then evaluate routing — and
does not describe a bypass configuration for this family. [Unresolved]

### 6.1 Migration workflow

This is the source's migration sequence, not a network change. It is not a bridge procedure,
and it is not presented as one.

**Prerequisites.** Inventory access to every television location; the account number; the
current router model; the ability to contact Verizon; customer approval for an equipment
exchange.

1. Inventory each room: box model, DVR role, coax path, HDMI or analog connection,
   remote-control integration, and the current router model.
   [Unresolved] — the inventory is routine, but the source does not say what the collected
   values are used for beyond replacement planning.
2. Confirm the current television subscription and the replacement equipment with Verizon
   (800-837-4966). Do not assume a specific replacement model.
   [Community-reported] — the contact channel and the instruction not to assume a
   replacement model are reported from Verizon's published migration material, which was
   not retrieved; the entitlement itself is account-specific. [Unresolved]
3. Warn the customer that existing DVR recordings do not transfer to replacement boxes, and
   obtain approval before exchanging equipment.
   [Community-reported]
4. Complete Verizon-supported activation and verify television service with the supplied
   router before changing the network.
   [Community-reported] — the order (activation, then network change) is stated by the
   source; the activation steps themselves are not reproduced here. [Unresolved]
5. Identify the replacement family — VMS1100, Fios TV One, or Fios TV+ — and follow the
   corresponding guide in this directory.
   [Unresolved] — the source gives this as a rule for which guide to use and does not state
   the selection criteria.
   [Unresolved]
6. Only then evaluate the direct ONT Ethernet handoff to the replacement router and any
   required MoCA LAN bridge, and retain the working ISP configuration for rollback.
   [Unresolved] — no such installation has been performed and recorded for this equipment
   family.
   [Unresolved]

**Preserve these warnings from the source, in substance:**

> Do not quote a MoCA retrofit as a way to restore retired service. (Source warning, preserved.)

> Obtain customer approval before exchanging equipment; DVR recordings do not transfer.
> (Source warning, preserved.)

> Retired boxes are not a viable rollback. (Source warning, preserved.)

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | Not applicable to this family; set-tops do not own the WAN | [Unresolved] |
| MTU | Not stated | [Unresolved] |
| WAN VLAN tagging | Not stated | [Unresolved] |
| PPPoE | Not required | [Community-reported] |
| MAC cloning | Not required | [Community-reported] |
| IPv6 | Not stated | [Unresolved] |

The two Community-reported rows reproduce general Fios WAN practice carried in the router
guides in this directory. They are not claims about legacy set-tops, which do not configure a
WAN at all. Do not use this table as the WAN plan for a replacement router: use the guide for
whichever replacement router is deployed.

---

## 8. Television and telephone dependencies

### 8.1 Set-top service dependency

- Video delivery on the Cisco family ceased around August 23, 2024 [Community-reported]
- Video delivery on the Motorola family ceased around April 15, 2025 [Community-reported]
- Digital adapters and CableCARDs require replacement [Community-reported]
- Multiroom capability varies across the QIP6416 / QIP7216 / QIP7232-P2 group; which models
  offer it is not stated [Unresolved]
- Whether any unit in this family still delivers service on an account not yet migrated is
  not established; the retirement notice is family-level and the entitlement is
  account-specific [Unresolved]

### 8.2 AV and control integration

- HDMI distribution, IR/IP control, and audio output must be verified in each room after
  replacement [Unresolved]
- Whether the replacement equipment offers the same IR/IP control integration the source
  tells you to inventory is not established [Unresolved]

### 8.3 Telephone

Not covered by the source for this family. Retain and test ONT voice as described in the
replacement-equipment guide. [Unresolved]

---

## 9. Installation verification

Applies to a migration, not to a bypass. Each item is testable against the replacement
equipment.

**Checklist status.** Every row in this checklist is
[Unresolved]: no field report exists for this equipment, so no item has been
observed to pass. A checked box records that a technician ran the item, not that
the item is verified; that requires a filed report meeting
[`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md) section 2.

- [ ] Every room inventoried: box model, DVR role, coax path, connection type, remote integration
- [ ] Subscription and replacement entitlement confirmed with Verizon for the account
- [ ] Customer acceptance obtained for the DVR recording loss
- [ ] Replacement equipment activated in Verizon's supported configuration
- [ ] Television service verified **before** any network change
- [ ] All subscribed services re-tested after the network change: live channels, guide, VOD,
      recording and playback, multiroom, app features
- [ ] HDMI distribution, IR/IP control, and audio output verified in every room
- [ ] WAN lease, negotiated speed, DNS, Wi-Fi, and reboot recovery verified
- [ ] Original working ISP configuration recorded and retained for rollback

---

## 10. Rollback procedures

**Rollback to retired boxes is not available.** The source is explicit: retired boxes are not
a viable rollback. [Community-reported]

1. Restore the activated replacement equipment and the original working router topology.
   [Unresolved] — the source states this as the rollback target without giving the sequence
2. Re-run the acceptance tests in section 9.
   [Unresolved]
3. Contact Verizon (800-837-4966) if television activation or service does not recover after
   the restore.
   [Unresolved] — the contact channel is from the source; the recovery outcome is not
   established.
   [Unresolved]

Do not attempt to re-provision a retired box as a recovery step. [Unresolved] — the source
warns against reinstating retired units but does not state what Verizon will do if asked.

---

## 11. Known limitations

- This equipment is retired: Cisco video delivery ended around August 23, 2024, Motorola
  around April 15, 2025. [Community-reported]
- DVR recordings do not transfer to replacement boxes. [Community-reported]
- A MoCA retrofit is not a route back to service. [Community-reported]
- Retired boxes are not a viable rollback. [Community-reported]
- No per-model port, link-rate, or MoCA-generation data is available in the source; a
  technician holding one of these units cannot identify its interface capabilities from this
  guide. [Unresolved]
- Ethernet and USB availability depended on application settings, so a unit that appears to
  lack Ethernet may or may not be provisioned to offer it. [Unresolved]
- Nothing in this guide has been field-tested. [Unresolved]

---

## 12. Unresolved questions

- **Q:** What interface capabilities does each QIP and CHS model actually have?
  - Tried: the source provides a role table only; the QIP7000 P2 manual was named but not
    retrieved.
  - Open because: no per-model datasheet or manual was retrieved. [Unresolved]
- **Q:** What differs between QIP7100 P1 and P2, and between QIP7232 and QIP7232-P2?
  - Tried: the suffixes are named in the source model table.
  - Open because: the source does not explain the designation. [Unresolved]
- **Q:** Which of CHS335 and CHS435 is the DVR, and which QIP models support multiroom?
  - Tried: the source gives "varies" for the QIP group and a shared role for the Cisco pair.
  - Open because: no per-model detail was found. [Unresolved]
- **Q:** Are any retired boxes still serving accounts that have not been migrated, and what
  does the migration deadline mean for such an account?
  - Tried: the retirement dates are stated; the account-level entitlement is not.
  - Open because: entitlement is account-specific and must be confirmed with Verizon.
    [Unresolved]
- **Q:** Does the QIP7000 architecture description transfer to any other QIP model?
  - Tried: the QIP7000 (P2) Series manual was opened for this revision; it covers the
    series as a whole but names individual models only as a list.
  - Open because: no per-model manual was opened, so the per-model detail is unknown. [Unresolved]
- **Q:** What does the replacement activation require of the router when it is performed with
  the supplied router?
  - Open because: no source in this guide identifies the activation step involved.
    [Unresolved]

---

## 13. Evidence classifications

**Counting rule.** These are literal marker counts in this file, produced by
[`tools/validate_guides.py`](../../tools/validate_guides.py) from the markers actually
present, not topic counts. A claim carrying two markers counts in both.
There are five classifications and no others; retrieval status is prose in section 14,
not a marker. The `§N (x)` breakdown is computed from the literal `## N.` section
headings and sums to the row total exactly; markers in section 13 itself are not
counted twice. Recompute after any edit; do not hand-adjust.

| Classification | Count | Per-section breakdown |
|---|---|---|
| Manufacturer-confirmed | 3 | §3 (2), §5 (1) |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 23 | §1 (7), §4 (3), §6 (3), §7 (2), §8 (3), §10 (1), §11 (4) |
| Unresolved | 46 | §1 (3), §2 (4), §3 (3), §4 (3), §5 (1), §6 (8), §7 (4), §8 (5), §9 (1), §10 (5), §11 (3), §12 (6) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Cisco and Motorola migration FAQ | Verizon | Not recorded; **not retrieved** | Retirement dates, replacement requirement, contact channel |
| 2 | Retired equipment list | Verizon | Not recorded; **not retrieved** | Family-level retirement classification |
| 3 | *QIP7000 (P2) Series Hybrid QAM/IP HD Set-top Terminal Installation Manual* | Motorola | **574702-001 a**; **retrieved and inspected** for this revision | QAM/IP architecture, embedded MoCA, coax distribution |
| 4 | Historical equipment inventory (community) | Community | Not recorded | Model list and roles |
| 5 | Fios router guides in this directory (CR1000A, G3100, G1100) | This repository | v0.1.0 | General Fios WAN practice reused in section 7 |

**Retrieval status.**

- **Source 3 — retrieved and inspected.** The Motorola QIP7000 (P2) Series Installation
  Manual (574702-001 a) was downloaded and read for this revision. It documents the
  series as a Hybrid QAM/IP HD set-top terminal with embedded MoCA, and its topology
  sections place the ONT, the broadband home router, and the set-tops on the shared coax
  distribution.
- **Sources 1, 2, 4 — identified only, not retrieved.** The Verizon migration FAQ, the
  retired-equipment list, and the community inventory were not opened. Every retirement
  date, the migration requirement, the contact channel, DVR-recording non-transfer, and
  every migration and rollback step rest on them and are community-reported, not quoted
  manufacturer text.
- **Source 5** is this repository's own guides and is not independent evidence.

Only the hardware/architecture statements drawn from source 3 are manufacturer-confirmed.
Its title page reads "QIP7000 (P2) Series / Hybrid QAM/IP HD Set-top Terminal /
Installation Manual", and its contents include "Connecting the Home Router - embedded MoCA
ONT", the MoCA set-top figures, and the ONT/home-router coax topology sections.
The inspected copy's SHA-256 prefix is recorded in `sources/README.md`; the document itself
is not committed.

The retirement dates are reproduced as the source states them ("around August 23, 2024" and
"around April 15, 2025"). They are approximate by the source's own wording.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Motorola QIP7000 manual was retrieved and inspected; the Verizon migration and retirement pages were not. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
| 0.1.1 | 2026-12-06 | Correction pass. Behavior, procedure, policy and firmware claims that rested on unretrieved documents were downgraded from Manufacturer-confirmed to Unresolved; hardware specification rows were requalified; section 13 was rebuilt from measured markers. | Preliminary |
| 0.2.0 | 2026-12-06 | Evidence reclassification pass. The (unretrieved) classification abolished; five classifications only. Every claim reassessed individually against documents that were opened; section 14 now states retrieval status in prose; section 13 regenerated from measured markers. | Preliminary |
