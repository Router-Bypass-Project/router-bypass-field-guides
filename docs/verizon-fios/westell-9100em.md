# Westell 9100EM Fios Router

**Equipment:** Westell 9100EM (Verizon Fios router; 9100VM is a listed sibling model)
**Service:** Verizon Fios
**Guide version:** 0.2.0
**Last updated:** 2026-12-06

## Summary

The Westell 9100EM is one of the original generation of Verizon Fios routers,
documented in a 2008 user guide. It has four 10/100 Base-T LAN ports, one Ethernet
WAN port, an F-type coax interface with both WAN and LAN functions, and 802.11b/g
wireless on an external antenna.

The source's strategy is to remove the router and keep the ONT: direct ONT Ethernet
handoff to the replacement router for internet, and a compatible standalone MoCA LAN
adapter for TV. **No model-specific field test has been completed**, which is stated with
its marker in section 11.
The single most important operational fact here is that the 2008 manual documents
Ethernet WAN **disabled** in its example configuration, and that a coax cable alone
does not prove coax is the internet handoff — on Fios the same coax frequently carries
TV networking. The handoff must be established before anything is changed.

Permanent reuse of the 9100EM is discouraged in the source because of its age and its
Fast Ethernet LAN ports.

---

## Evidence classification markers

Every claim in this guide ends with one of the following five markers. They are
defined in [`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md).

Marker density rule: put a marker on the smallest unit that carries a fact — a table
cell, a bullet, or a clause stating its own fact. A marker on a parent bullet does
not cover a sub-bullet, a table row, or a continuation line.

| Marker name | Meaning | Source required |
|---|---|---|
| `[Manufacturer-confirmed]` | see VERIFICATION-STANDARDS.md §1 | see §14 |
| `[Field-verified]` | see VERIFICATION-STANDARDS.md §2 | see §14 |
| `[Independently corroborated]` | see VERIFICATION-STANDARDS.md §3 | see §14 |
| `[Community-reported]` | see VERIFICATION-STANDARDS.md §4 | see §14 |
| `[Unresolved]` | see VERIFICATION-STANDARDS.md §5 | see §12 |

When in doubt, choose the weaker classification.

---

## 1. Equipment identification

The interface values and the administrative page references in this guide come from
the Verizon 9100EM user guide, documented as 030-300554 Rev. A, June 2008 — the most
fully identified manufacturer document across this batch. See section 14.

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | Westell, built for Verizon | `[Community-reported]` — the official 9100EM user guide does not name Westell; attribution rests on vendor documentation and FCC filings |
| Model family | 9100EM; the 9100VM is a separate FCC-registered model (CH89100VMXX-10) | `[Manufacturer-confirmed]` for the 9100EM model; `[Community-reported]` for the 9100VM relationship |
| Device class | Legacy residential Fios router, downstream of the Fios ONT | `[Manufacturer-confirmed]` |
| LAN | Four RJ45 ports, 10/100 Base-T | `[Manufacturer-confirmed]` |
| WAN | One RJ45 Ethernet port; **exact rated speed not verified** | `[Unresolved]` |
| Coax | F-type MoCA; both WAN and LAN functions documented | `[Manufacturer-confirmed]` — the guide shows WAN Coax and LAN Coax LEDs and an F-type coax connector |
| Wireless | 802.11b/g with external antenna | `[Manufacturer-confirmed]` |
| Power | 12 VDC; use the original supply | `[Manufacturer-confirmed]` |

**Record before work.** Model (9100EM versus any other variant), hardware revision,
firmware, active WAN medium, ONT model, and subscribed services. `[Unresolved]` —
required by the source; the revision differences that matter are not documented.

**Identification cautions.**

- The 9100EM and 9100VM are distinct FCC-registered models; do not assume identical
  revisions. `[Community-reported]` — the model numbers differ in the FCC ID registration;
  how the two models differ beyond the model name is `[Unresolved]`.
- The WAN port's rated speed is **not** stated by the source. Do not report a speed
  result from a test behind that port without measuring the negotiated link.
  `[Unresolved]`

---

## 1A. Determining the existing handoff

**This section is the prerequisite for everything after it, and it is the one place
this guide spends its strongest evidence.**

- Inspect the label, firmware, cabling, and WAN status LEDs. `[Unresolved]` — the
  source names LEDs as an identification aid without stating what each indicates.
- In My Network > Network Connections, identify the active broadband connection —
  Ethernet or Coax. `[Manufacturer-confirmed]` — the page mapping appears in the
  inspected user guide (section 12, My Network; section 7, Configuring Your Broadband
  Connection). Whether a given unit's Ethernet WAN is enabled remains site-specific.
- **A coax cable alone does not establish that coax is the internet handoff.** On Fios
  the same coax frequently carries TV networking. `[Unresolved]` — the source states
  the caution; the test that distinguishes the two is not described.

**The 2008 manual documents the Ethernet WAN as disabled in its example
configuration.** `[Community-reported]` `[Unresolved]` — the fact is reported for
the manual example, but whether an individual installed unit has Ethernet WAN
enabled, and whether the ONT is delivering an active Ethernet handoff, must be verified
on site. The ONT must supply an active Ethernet handoff before the replacement router
can replace a coax-fed router.

**Stop condition.** If you cannot establish which interface is the active internet
handoff, stop. A coax LAN adapter cannot be substituted for an ONT coax WAN handoff,
and connecting the replacement router's WAN to a coax that is carrying TV networking
will produce a confusing failure rather than a clean one.

---

## 2. Deployment decision

| Existing service | Recommended approach | Classification |
|---|---|---|
| Internet only, active Ethernet handoff | Direct ONT Ethernet to the replacement router WAN | `[Unresolved]` |
| Internet only, coax handoff | Arrange Ethernet cabling and ask Verizon to provision the Ethernet handoff first | `[Unresolved]` |
| Internet and TV | Preserve the coax distribution; evaluate a compatible standalone MoCA LAN adapter | `[Unresolved]` |
| Telephone | Retain the ONT; the router is not the voice device | `[Unresolved]` |

**True coax WAN bridge is not verified; do not promise it.** `[Unresolved]`

**Permanent reuse of the Westell is discouraged** because of its age and its Fast
Ethernet LAN limits. `[Unresolved]` — the recommendation is the source's; no reuse test
is recorded.

**Historical difficulty.** The source records community discussion of "historical
difficulty bridging the Westell". `[Community-reported]` — one community thread,
which was not opened, with no firmware or revision stated.

---

## 3. Hardware revisions

The source does not enumerate 9100EM hardware revisions and lists "hardware revision
differences" among its unresolved items.

- Revision list: not documented `[Unresolved]`
- How the 9100VM differs from the 9100EM in hardware: not documented `[Unresolved]`
- Whether any revision changes the WAN port rate, MoCA version, or radio standard:
  not documented `[Unresolved]`

Record the revision from the label regardless.

---

## 4. Firmware considerations

One firmware-level document is identified precisely: the user guide is Rev. A, June
2008, which gives a dated reference point for its page-based menu paths.

- Current firmware on any installed unit: not recorded `[Unresolved]`
- Whether the 2008 manual's page paths still match a current unit: not verified
  `[Unresolved]`
- Whether the unit has received any firmware update since 2008: not known
  `[Unresolved]`

---

## 5. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | Ethernet handoff required; coax handoff needs Verizon provisioning | `[Unresolved]` |
| Television | Preserve coax distribution; a compatible standalone MoCA LAN adapter is a candidate | `[Unresolved]` |
| Telephone | ONT voice independent of the router; test inbound and outbound | `[Unresolved]` |

---

## 6. Supported network topologies

**Topology A — Internet only (preferred)**

```
Fios ONT (Ethernet handoff) → Ethernet → [replacement router WAN] → LAN
```

The Westell is removed from the path. `[Unresolved]` — described, never recorded for a
9100EM.

**Topology B — Internet with TV, standalone MoCA adapter**

```
Fios ONT ─┬─ coax ────→ TV splitter and TV endpoints
          └─ Ethernet ─→ [replacement router WAN]

[replacement router LAN] ─→ standalone MoCA adapter ─→ coax distribution
```

Compatibility with the deployed set-top boxes is not established. `[Unresolved]`

**Topology C — East-west reuse of the 9100EM as a LAN bridge**

The source does **not** present this as a deployment option. It describes the exact
bridge and DHCP disable sequence as unverified and confines any testing to a lab. See
the preserved warning in section 7. `[Unresolved]`

---

## 7. Bridge mode and router bypass procedures

### 7.1 Preflight and migration

**Scope note.** This is the source's proposed sequence. No model-specific field test
has been completed. Each step carries its own `[Unresolved]` marker;
VERIFICATION-STANDARDS.md section 4 excludes multi-step procedures from
community-reported status.

1. Record subscribed internet, television, and voice services. Photograph cabling and
   capture the existing WAN, LAN, DHCP, and TV settings. Obtain customer approval for
   downtime. `[Unresolved]`
2. If coax WAN is active, arrange Ethernet cabling to the ONT and ask Verizon to
   provision Ethernet. **Confirm that the original handoff can be restored if
   necessary.** Do not disconnect TV coax or reset the ONT. The
   ordering and the restoration question are the source's; the provisioning path is
   Verizon's.
   `[Unresolved]`
3. Preconfigure the replacement router WAN for DHCP, default MTU, and no VLAN tag as
   the normal starting point. Confirm any unusual legacy authentication with Verizon.
   The source notes the 2008 manual also describes provider-specific
   protocol settings.
   `[Unresolved]`
4. Release the old WAN lease if available; the exact firmware menu is not verified.
   Disconnect the Westell WAN and connect ONT Ethernet to the replacement router WAN.
   Verify address, gateway, DNS, and link speed. `[Unresolved]`
5. If TV is subscribed, connect a compatible MoCA LAN adapter to the replacement
   router LAN and the existing coax distribution. Test every subscribed TV feature
   before acceptance. `[Unresolved]`

**Reported legacy administrative paths.** These are the source's citations to the
9100EM user guide.

**Why these are not Manufacturer-confirmed.** The 030-300554 guide was opened, but it is
a 2008 document and these are **procedures** — menu sequences a technician follows on a
unit that has had firmware updates since. The guide documents the My Network > Network
Connections and Quick Setup pages of its era; the full path strings below are the
source's, not a quotation from the 2008 manual. A procedural claim on an outdated
document stays `[Community-reported]`, and none has been verified against a current unit.

| Function | Documented path | Page | Classification |
|---|---|---|---|
| WAN status | My Network > Network Connections | Not stated | `[Community-reported]` |
| Ethernet WAN | Broadband Connection (Ethernet) > Configure Connection > Quick Setup > WAN Interface | pp. 75–76 | `[Community-reported]` |
| Coax WAN | Broadband Connection (Coax) > Configure Connection | pp. 80–81 | `[Community-reported]` |
| DHCP | Advanced > IP Address Distribution > Network (Home/Office) | p. 203 | `[Community-reported]` |
| LAN-to-MoCA reuse | Candidate only; exact bridge and DHCP disable sequence unverified | — | `[Unresolved]` |

### 7.2 LAN-to-MoCA reuse — lab only

**The source states: "If testing reuse in a lab, isolate the unit first."** This is not
a deployment procedure. The exact bridge and DHCP-disable sequence is unverified.

> **Do not deploy a DHCP-disabled 9100EM on a production LAN.** The source requires
> reboot and DHCP persistence tests before any deployment. A Fast Ethernet bridge must
> expose the 9100EM's LAN management address after DHCP is disabled; if that address
> is lost there is no documented recovery path short of a factory reset on a 2008-era
> firmware, which this guide cannot reconstruct.

**Lab-only sequence, as the source states it.**

1. Isolate the unit from any other network. `[Unresolved]`
2. Assign a nonconflicting management IP. `[Unresolved]`
3. Disable DHCP. The documented path is Advanced > IP Address
   Distribution > Network (Home/Office), p. 203; persistence untested.
   `[Unresolved]`
4. Disable wireless. `[Unresolved]`
5. Leave WAN disconnected and verify **only** LAN-to-coax bridging. `[Unresolved]`
6. Do not deploy without reboot and DHCP persistence tests. `[Unresolved]`

**Record before lab test.** Management IP, whether it is static, the DHCP pool range,
and the original DHCP reservations. Not stated by the source; required here because
this is the one step that can strand a unit.

---

## 8. Television and telephone dependencies

### 8.1 Television

- Preserve the coax distribution; a compatible standalone MoCA LAN adapter is the
  candidate solution. `[Unresolved]`
- Test every subscribed TV feature: live channels, guide, VOD, DVR, multiroom, and
  remote app. `[Unresolved]`
- The source names no specific set-top box models for this guide. `[Unresolved]`

### 8.2 Telephone

- ONT voice: inbound and outbound calls, where subscribed. `[Unresolved]`

---

## 9. Installation verification

- [ ] Active internet handoff established on site — Ethernet or coax — and recorded
- [ ] WAN address and negotiated Ethernet speed recorded; WAN IP compared with an
      external IP check
- [ ] Wired throughput, DNS, Wi-Fi, and client DHCP confirmed (from the replacement
      router only)
- [ ] All TV boxes: live channels, guide, VOD, DVR, multiroom, and remote app where
      subscribed
- [ ] ONT voice inbound and outbound calls, where subscribed
- [ ] Gateway reboot, power recovery, and TV reconnection tested
- [ ] Model, hardware revision, firmware, test results, and exceptions recorded
- [ ] If any reuse testing was performed in a lab: the management address, DHCP pool,
      and DHCP persistence result recorded on the ticket

---

## 10. Rollback procedures

**Internet migration (section 7.1):**

1. Disconnect the replacement router and any added MoCA adapter.
   `[Unresolved]`
2. Restore the original cabling and Westell settings.
   `[Unresolved]`
3. If Verizon changed ONT provisioning, request restoration of the original handoff, or
   configure the original router for the newly active Ethernet handoff with ISP
   assistance. The source states both options without documenting
   either.
   `[Unresolved]`
4. Confirm internet, TV, and voice.
   `[Unresolved]`
5. Avoid factory resets as routine recovery.
   `[Unresolved]`

**Lab reuse testing (section 7.2):**

1. Set a laptop to a static address on the recorded management subnet, outside the
   recorded DHCP pool.
   `[Unresolved]`
2. Reach the unit at the recorded management IP. If it does not answer, the documented
   recovery path is not known; contact Verizon before resetting. `[Unresolved]`
3. Re-enable DHCP on the documented path (p. 203). `[Unresolved]`
4. Re-enable wireless. `[Unresolved]`
5. Return the unit to the original configuration.
   `[Unresolved]`

---

## 11. Known limitations

- Four 10/100 Base-T Fast Ethernet LAN ports; the LAN side is capped at 100 Mbps
  regardless of the replacement router. `[Manufacturer-confirmed]`
- WAN port rated speed is not stated; do not assume gigabit. `[Unresolved]`
- MoCA version is not stated. `[Unresolved]`
- 802.11b/g wireless only, with an external antenna. `[Manufacturer-confirmed]`
- No true coax WAN bridge is verified. `[Unresolved]`
- The 2008 manual's example configuration has Ethernet WAN disabled; an installed unit
  may not be ready for an Ethernet handoff without ONT-side provisioning.
  `[Unresolved]`
- The device is far out of current support and security lifecycles; the source records
  "historical difficulty bridging the Westell". `[Community-reported]`

---

## 12. Unresolved questions

- **Q:** What is the exact rated WAN port speed of the 9100EM?
  - Open because: the source records it as not verified, and no datasheet was
    retrieved. `[Unresolved]`
- **Q:** Which MoCA version does the 9100EM use?
  - Open because: the source does not state it. `[Unresolved]`
- **Q:** Which hardware revisions exist, and how does the 9100VM differ?
  - Open because: not documented. `[Unresolved]`
- **Q:** What does the current firmware on an installed 9100EM expose, given a 2008
    Rev. A manual?
  - Open because: no current firmware is documented. `[Unresolved]`
- **Q:** Is a true WAN bridge available on any 9100EM firmware?
  - Open because: not verified. `[Unresolved]`
- **Q:** What happens to the LAN management address and DHCP when a 9100EM is
    DHCP-disabled and rebooted?
  - Open because: the source requires persistence tests and none are recorded.
    `[Unresolved]`
- **Q:** Is there a compatible standalone MoCA LAN adapter for current Fios TV
    equipment, and does it interoperate with the 9100EM coax network if one were
    retained?
  - Open because: not established. `[Unresolved]`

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
| Manufacturer-confirmed | 9 | §1 (7), §11 (2) |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 11 | §1 (4), §2 (1), §7 (5), §11 (1) |
| Unresolved | 63 | §1 (7), §2 (6), §3 (3), §4 (3), §5 (3), §6 (3), §7 (13), §8 (4), §10 (10), §11 (4), §12 (7) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | *Verizon FiOS Router (Model 9100EM) User Guide* | Verizon | **030-300554 Rev. A, June 2008**; **retrieved and inspected** for this revision (pp. 5–10 hardware, §12 My Network) | Interfaces, LAN ports, WAN/coax connectors, radio, power, My Network page mapping |
| 2 | Verizon Community: Westell migration discussion (historical, not official support) | Community | Not recorded | Direct Ethernet migration caveats |
| 3 | Verizon Community: coax bridge discussion (historical) | Community | Not recorded | Historical bridging difficulty |

**Retrieval status.**

- **Source 1 — retrieved and inspected.** The Verizon 9100EM user guide PDF was
  downloaded and its text read for this revision. It is 030-300554 Rev. A, June 2008.
  Quoted basis: "4-Port 10/100 BaseT Ethernet LAN switch", "Four LAN Ethernet connectors
  (RJ-45)", "WAN Ethernet connector (RJ-45)", "Power connector (12 VDC) barrel",
  "Wireless 802.11b/g SMA connector and antenna", and a coax connector "Compatible with
  the Multimedia over Coax Alliance (MoCA) standards" with separate WAN Coax and LAN Coax
  LEDs.
  It documents a 4-port 10/100 Base-T Ethernet LAN switch, an Ethernet WAN RJ-45, an
  F-type coax MoCA connector with WAN and LAN functions, 802.11b/g with an SMA antenna
  connector, a 12 VDC power connector, and the My Network > Network Connections page.
- **Sources 2 and 3 — identified only, not retrieved.** Both are historical community
  discussions; they were not opened and support no manufacturer-confirmed claim.

**What source 1 does not settle.** The document is from 2008 and describes its era's
firmware, so any menu path is a 2008-era procedure and remains community-reported. It
does not name Westell; the manufacturer attribution is therefore community-reported,
resting on Westell's own material rather than on the Verizon guide. Model numbers:
the guide covers 9100EM and its FCC ID block is registered to the 9100VM family; the
relationship between the two variants is community-reported.

The inspected copy's SHA-256 prefix is recorded in `sources/README.md`; the document itself is not committed. URLs for the other references are not reproduced because none was re-verified.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Verizon 9100EM user guide was retrieved and inspected; the community discussion threads were not. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
| 0.1.1 | 2026-12-06 | Correction pass. Behavior, procedure, policy and firmware claims that rested on unretrieved documents were downgraded from Manufacturer-confirmed to Unresolved; hardware specification rows were requalified; section 13 was rebuilt from measured markers. | Preliminary |
| 0.2.0 | 2026-12-06 | Evidence reclassification pass. The (unretrieved) classification abolished; five classifications only. Every claim reassessed individually against documents that were opened; section 14 now states retrieval status in prose; section 13 regenerated from measured markers. | Preliminary |
