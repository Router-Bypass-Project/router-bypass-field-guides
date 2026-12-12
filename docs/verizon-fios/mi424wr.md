# Actiontec MI424WR Fios Router

**Equipment:** Actiontec MI424WR (Verizon Fios router), multiple hardware revisions
**Service:** Verizon Fios
**Guide version:** 0.2.0
**Last updated:** 2026-12-06

## Summary

The MI424WR is a **legacy Fios router**, built by Actiontec for Verizon and issued over
roughly a decade of Fios service. It is a router, not a DOCSIS modem. **Revision
differences matter a great deal on this model, and most revisions are undocumented.**
The source distinguishes an early unit, the C/D/F family, a separate Rev G manual, and
Rev I, but it records exact port rates and MoCA generation only for the early unit and
Rev I; everything between is described as "legacy variants" that the reader is told not
to extrapolate from.

The preferred strategy in the source is to retire the Actiontec and connect the ONT
Ethernet handoff directly to the replacement router's WAN. Television support is
conditional: a compatible standalone MoCA LAN adapter is the first choice, and
retaining a MI424WR as a MoCA LAN bridge is a candidate reuse, not a validated
solution. A coax LAN adapter is **not** a substitute for an ONT coax WAN handoff.

The strongest claim in this guide is at the revision-interface level and rests on the
Verizon MI424WR rev. I user manual that was opened for this revision; no MI424WR
installation has been field-verified. The single most important thing a technician can do
on this model is read the model's revision marking off the unit and record it. The
revision-interface facts are classified in section 2 and the absence of field verification
in section 11; this summary carries no markers.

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

## 1. Equipment identification and revision

**Read the revision first.** The MI424WR was manufactured in several revisions that do
not share port rates, radio standards, or MoCA behavior. The source states plainly:
do not infer the revision from enclosure color alone. `[Unresolved]` — the source does
not record a definitive label-based identification procedure for every revision, so
this guide cannot give a reliable color-to-revision table. See section 2.

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | Actiontec, built for Verizon | `[Community-reported]` — the official Verizon MI424WR rev. I manual does not name the OEM |
| Model | MI424WR rev. I (this guide's manual) | `[Manufacturer-confirmed]` |
| Device class | Legacy residential Fios router, downstream of the Fios ONT; not a DOCSIS modem | `[Manufacturer-confirmed]` |
| WAN options | Ethernet WAN and coax WAN | `[Manufacturer-confirmed]` — Rev I manual, front/rear panel and specifications. The table is written for Rev I; earlier revisions' WAN options are community-reported |
| Coax LAN | Present | `[Manufacturer-confirmed]` — Rev I manual, as above |
| Default management address | Not stated in the source | `[Unresolved]` |

**Record before work.** Exact revision, firmware, active WAN medium, and ONT model.
`[Unresolved]` — required by the source; no MI424WR capture form or field dataset
exists.

**Identification cautions.**

- The MI424WR is frequently confused with later Verizon routers. It is a different
  device from the G1100 and the G3100 and the guides do not transfer.
  `[Unresolved]` — the source implies this by distinguishing generations; no explicit
  comparison was recorded.
- Enclosure color is not a reliable revision indicator. `[Unresolved]` — the source
  forbids inferring the revision from color but does not state which colors map to
  which revisions.

---

## 2. Hardware revisions

This is the defining section for the MI424WR. The source distinguishes four revision
groups and is explicit that most of what lies between them is undocumented.

| Revision group | Documented capability | Notes | Classification |
|---|---|---|---|
| Early MI424WR | Four 10/100 LAN ports; 802.11b/g; Ethernet and coax WAN; coax LAN | Attributed to a Verizon legacy manual and a documentation set, neither of which was inspected | `[Community-reported]` |
| C / D / F | Shared manual describes 10/100 LAN; described as "legacy variants" | The source warns: confirm the exact unit and firmware; do not extrapolate radio or MoCA generation | `[Community-reported]` |
| G | Verizon lists a separate Rev G manual | Exact port rates and MoCA generation **not verified in the source** | `[Unresolved]` |
| Rev I | Four gigabit LAN ports; 802.11b/g/n; separate WAN and LAN MoCA channels; Ethernet WAN | Confirm negotiation on the unit | `[Manufacturer-confirmed]` — the Verizon MI424WR rev. I User Manual was opened for this revision (source 1) |
| Any other revision | Not documented | — | `[Unresolved]` |
| Coax frequency plan | Rev I manual specifications list WAN MoCA 975–1025 MHz (single channel) and LAN MoCA 1125–1425 MHz (6 channel) | A physical fact, quoted from the inspected manual; the legacy manuals' figures were not inspected | `[Manufacturer-confirmed]` — for Rev I only |


**Revision differences matter.**

- Port speed: Rev I has a 4-port 10/100/1000 Mbps switch, per the inspected manual. Early
  units are reported as 10/100 and will cap a >100 Mbps service regardless of what the
  replacement router can do. `[Manufacturer-confirmed]` for Rev I; `[Community-reported]`
  for early units.
- Radio: Rev I is 802.11b/g/n per the inspected manual; early and C/D/F units are reported
  as 802.11b/g. `[Manufacturer-confirmed]` for Rev I; `[Community-reported]` for early and
  C/D/F units.
- MoCA generation: **not verified for any revision in the source.** The source says
  only that early units and Rev I have separate WAN and LAN MoCA channels and that
  frequency ranges are listed in the manuals. `[Unresolved]`

**What is not documented.** The source does not provide:

- a complete revision list `[Unresolved]`
- a revision-by-revision table of port speeds and radio standards in a single place
  `[Unresolved]`
- a revision-to-MoCA-generation mapping (for example, whether any revision is MoCA 1.0
  versus 1.1) `[Unresolved]`
- any statement that the firmware behaves the same across revisions `[Unresolved]`

**Do not fill these gaps with plausible values.** A technician who needs any of the
above must measure it on the unit. This guide deliberately leaves them open.

---

## 3. Firmware considerations

The source states that menu paths, lease release, and backup controls "vary by
firmware and are not verified". No firmware version is stated for any behavior.

- Firmware versions in scope: not stated `[Unresolved]`
- Menu paths by firmware family: not documented `[Unresolved]`
- Whether the source's quoted Rev I path exists on all Rev I firmware:
  `[Unresolved]`
- Persistence of DHCP and bridge settings across reboot and firmware update:
  `[Unresolved]`

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet — Ethernet WAN | Retire the Actiontec and connect ONT Ethernet to the replacement router WAN | `[Unresolved]` |
| Internet — coax WAN | Requires Ethernet provisioning from Verizon before the Actiontec is removed | `[Unresolved]` |
| Television | Compatible standalone MoCA LAN adapter if validated; retaining the Actiontec as a MoCA LAN source is a candidate reuse | `[Unresolved]` |
| Telephone | ONT-based; keep independent of router replacement and test subscribed voice | `[Unresolved]` |

**A coax LAN adapter is not an ONT coax WAN handoff.** The source states this
explicitly: obtain Ethernet provisioning from Verizon before migrating from a coax-fed
line. `[Community-reported]` — the design distinction is a property of MoCA, not a
MI424WR-specific test, and it was not found stated in the inspected manual.

---

## 5. Supported network topologies

**Topology A — Retire the Actiontec, internet only (preferred)**

```
Fios ONT (Ethernet handoff) → Ethernet → [replacement router WAN] → LAN
```

Preferred by the source: it avoids permanent reuse of obsolete routing and Wi-Fi
hardware. `[Unresolved]` — the preference is stated; no installation is recorded.

**Topology B — Internet with TV, compatible standalone MoCA adapter**

```
Fios ONT ─┬─ coax ────→ TV splitter and TV endpoints
          └─ Ethernet ─→ [replacement router WAN]

[replacement router LAN] ─→ standalone MoCA adapter ─→ coax distribution
```

The first choice for TV in the source. Whether the adapter is compatible with the
deployed set-top boxes is not established. `[Unresolved]`

**Topology C — Internet with TV, MI424WR reused as a MoCA LAN source (conditional)**

```
Fios ONT ─┬─ coax ────→ TV splitter and TV endpoints
          └─ Ethernet ─→ [replacement router WAN]

[replacement router LAN] ─→ MI424WR LAN  (Actiontec DHCP and Wi-Fi disabled)
MI424WR coax ─→ TV distribution          (Ethernet WAN disconnected)
```

A candidate configuration, not a certified TV solution. `[Unresolved]` — no MI424WR
install has been field-verified for this source.

---

## 6. Bridge mode and router bypass procedures

### 6.1 ONT Ethernet migration

**Scope note.** This is the source's proposed migration. It has not been performed and
recorded for any MI424WR revision. Each step carries its own `[Unresolved]` marker;
VERIFICATION-STANDARDS.md section 4 excludes multi-step procedures from
community-reported status.

1. Inventory TV boxes, telephone service, static IPs, port forwards, and existing
   network settings. Photograph cabling and save the configuration where supported.
   The source warns that backup controls vary by firmware; which
   revisions can export a configuration is not known.
   `[Unresolved]`
2. Identify the active WAN using status LEDs and the router connection status.
   LED and status-screen meanings are not documented per revision.
   `[Unresolved]`
3. If coax WAN is active, arrange Ethernet cabling to the ONT and ask Verizon to
   activate ONT Ethernet. **Confirm the rollback option with Verizon before changing
   provisioning.** The ordering is the source's; the provisioning
   path is Verizon's.
   `[Unresolved]`
4. Preconfigure the replacement router WAN for DHCP, default MTU, no VLAN tag, and no
   MAC clone unless the service requires otherwise. Release the existing WAN lease if
   the firmware exposes that control. `[Unresolved]` as a step; whether a lease-release
   control exists on any MI424WR revision is not verified.
   `[Unresolved]`
5. Disconnect the Actiontec WAN and connect ONT Ethernet to the replacement router
   WAN. Confirm link speed, WAN address, DNS, and internet access. Leave the ONT coax
   connected to TV distribution if required. `[Unresolved]`
6. Run the acceptance tests in section 9. `[Unresolved]`

### 6.2 Optional LAN-to-MoCA reuse (conditional)

**Candidate only. Configure offline using a laptop.**

Example addressing: replacement router LAN at 192.168.1.1; MI424WR management address
192.168.1.254, outside the replacement router's DHCP pool.

> **Do not disable the Actiontec DHCP server and Wi-Fi until step 0 is recorded on the
> ticket.** The source's own sequence disables DHCP and Wi-Fi together. Once DHCP is
> off and the WAN is disconnected, the Actiontec is reachable only by a static address
> on the recorded subnet. If the management address was DHCP-assigned it will already
> have moved, and on an undocumented legacy firmware there is no documented way back in
> other than a reset.

**Step 0 — Record before disabling DHCP.** Write all of the following on the ticket:

| Record | Why |
|---|---|
| (a) MI424WR management address (LAN IP shown in the interface) | Static address the laptop must use after DHCP is off |
| (b) MI424WR DHCP pool start and end | Confirms no overlap with the replacement router's LAN range |
| (c) Whether the management address is DHCP-assigned or static | A DHCP-assigned management address can move and strand the technician |
| (d) Existing LAN subnet and any DHCP reservations | Reservations must be re-created in rollback |
| (e) Laptop static-IP settings ready: same subnet as (a), outside pool (b) | Enables re-entry without DHCP |
| (f) Coax WAN state — active or inactive | Coax WAN must be inactive before the coax LAN is bridged into another network |

If (c) cannot be determined, set a static address on a laptop and confirm it can reach
the MI424WR management page *before* disabling DHCP. If it cannot, stop.

**Procedure.**

1. Assign an unused management address on the replacement router's LAN, outside its
   DHCP pool — example 192.168.1.254 on a 192.168.1.0/24 network. `[Unresolved]` —
   menu path unverified on this model.
   `[Unresolved]`
2. Disable Actiontec DHCP. One routine for Rev I only: On a
   Rev I unit, the reported path is Advanced > IP Address Distribution > Network
   (Home/Office) > Disabled. `[Unresolved]` for every other revision and every other
   firmware.
   `[Community-reported]`
3. Disable Actiontec Wi-Fi. No source-confirmed effect on Rev I, and
   the source warns radio behavior must not be extrapolated between revisions.
   `[Unresolved]`
4. Ensure the coax LAN interface remains in the home LAN bridge and coax WAN is
   inactive. `[Unresolved]`
5. Connect one Actiontec LAN port to the replacement router LAN and coax to the TV
   distribution. Leave the Ethernet WAN disconnected. `[Unresolved]`
6. **Never create a second Ethernet-to-coax bridge on the same segment.** The source
   names this as a loop hazard. `[Unresolved]`
7. Confirm only the replacement router provides DHCP. `[Unresolved]`
8. **Reboot the Actiontec and repeat.** If it is serving DHCP, or the coax bridge did
   not survive, **stop**: roll back per section 10 and record what happened.
   `[Unresolved]`

**Source statement, preserved:** "This is a candidate configuration, not a certified TV
solution."

> **No inbound port forwarding is prescribed.** Port forwarding is not a substitute for
> a working configuration. (Source warning, preserved.)

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP from the ONT | `[Community-reported]` |
| MTU | Default | `[Community-reported]` |
| WAN VLAN tagging | Not required unless service-specific requirements dictate otherwise | `[Community-reported]` |
| PPPoE | Not required | `[Community-reported]` |
| MAC cloning | Not required unless service-specific requirements dictate otherwise | `[Community-reported]` |
| IPv6 | Not discussed in the source for the WAN; the MI424WR generation predates widespread Fios IPv6 | `[Unresolved]` |

---

## 8. Television and telephone dependencies

### 8.1 Legacy QIP and VMS1100 / IPC1100

- Validate guide, VOD, and DVR over the MoCA LAN. `[Unresolved]`
- The source names no individual QIP model numbers. `[Unresolved]`

### 8.2 Fios TV One (VMS4100 / IPC4100) and Fios TV+

- **Do not assume this older bridge is compatible.** Prefer newer compatible equipment
  and retain the supported Verizon router for activation. `[Unresolved]`
- No Fios TV One or TV+ test behind a MI424WR bridge is recorded. `[Unresolved]`

### 8.3 Telephone

- ONT-based telephone should remain independent of router replacement; test the
  subscribed voice service. `[Unresolved]`

---

## 9. Installation verification

- [ ] Exact hardware revision recorded from the unit (not inferred from color)
- [ ] Firmware version recorded
- [ ] WAN address and negotiated Ethernet speed recorded; wired speed test and DNS
      confirmed
- [ ] LAN speed measured on a 10/100 revision; do not report a speed result that the
      unit's own ports cap
- [ ] Wi-Fi and wired client access confirmed (through the replacement router)
- [ ] **No duplicate DHCP server on the LAN.** If the Actiontec was retained per
      section 6.2, repeat this check after a full reboot and a power cycle; if it is
      competing, stop and roll back
- [ ] **LAN-to-MoCA conversion only:** management address, DHCP pool, assignment type,
      reservations, and coax WAN state recorded (section 6.2 step 0) before DHCP was
      disabled
- [ ] All subscribed TV channels, guide, VOD, local and multiroom DVR, and remote app
      features confirmed
- [ ] Inbound and outbound telephone calls confirmed, if subscribed
- [ ] Gateway and MoCA equipment rebooted; recovery and DHCP persistence confirmed
- [ ] Model, revision, firmware, topology, test results, and customer-approved
      limitations recorded

---

## 10. Rollback procedures

**ONT Ethernet migration (section 6.1):**

1. Disconnect the replacement router from the ONT.
   `[Unresolved]`
2. Reconnect the Actiontec WAN. If the ONT handoff was changed from coax to Ethernet,
   reconnect over the newly active Ethernet WAN, or ask Verizon to restore the original
   coax WAN provisioning. Restoring the prior handoff is a Verizon
   action.
   `[Unresolved]`
3. Restore the original Actiontec configuration and cabling.
   `[Unresolved]`
4. Confirm internet, TV, and voice.
   `[Unresolved]`
5. Do not factory reset as a routine recovery step.
   `[Unresolved]`

**LAN-to-MoCA reuse (section 6.2) — includes DHCP re-enable:**

1. Set a laptop to a static address on the Actiontec's subnet, outside its DHCP pool,
   using section 6.2 step 0 values.
   `[Unresolved]`
2. Open the management interface at the recorded address (a). If it does not answer,
   try the pool start and end from (b), and try a direct laptop-to-LAN connection.
   `[Unresolved]`
3. Re-enable DHCP. On Rev I the reverse of the reported path is the
   expected location; on other revisions it is undocumented.
   `[Unresolved]`
4. Re-create the DHCP reservations recorded in (d). `[Unresolved]`
5. Re-enable Wi-Fi. `[Unresolved]`
6. Disconnect the replacement router LAN uplink and any added MoCA equipment.
   `[Unresolved]`
7. Reconnect the original WAN and coax connections and reboot.
   `[Unresolved]`
8. Confirm internet, TV, and voice. `[Unresolved]`
9. If management access cannot be restored, **stop and contact Verizon**. Do not
   factory reset; on an undocumented legacy revision, a reset removes a configuration
   this guide cannot reconstruct.
   `[Unresolved]`

---

## 11. Known limitations

- The MI424WR is a legacy router with no verified current security support status.
  `[Unresolved]`
- Early units and the C/D/F family are reported to have 10/100 LAN ports, capping LAN
  throughput below 100 Mbps. `[Community-reported]`
- Rev I is 802.11b/g/n with a 10/100/1000 Mbps switch per the inspected manual;
  C/D/F and early units are reported as 802.11b/g. `[Manufacturer-confirmed]` for Rev I;
  `[Community-reported]` for the others.
- MoCA generation per revision is not documented; behavior must not be extrapolated.
  `[Unresolved]`
- A coax LAN adapter cannot replace an ONT coax WAN handoff. `[Community-reported]`
- The LAN-to-MoCA reuse is a bridge, not transparent WAN passthrough. `[Unresolved]`
- No revision has a field-verified bypass recorded here. `[Unresolved]`

---

## 12. Unresolved questions

- **Q:** Which revisions exist beyond early, C/D/F, G, and I, and what are their port
  rates, radio standards, and MoCA generations?
  - Tried: the source distinguishes four groups and explicitly does not extrapolate.
  - Open because: no complete revision table exists. `[Unresolved]`
- **Q:** What MoCA generation does Rev G and Rev I use, and does it interoperate with
  current Fios TV equipment?
  - Open because: the source says "not verified in this guide". `[Unresolved]`
- **Q:** Which revisions expose a DHCP lease release control, and what is its path?
  - Open because: the source says menu paths vary by firmware and are not verified.
    `[Unresolved]`
- **Q:** Does a MI424WR in LAN-to-MoCA mode keep DHCP off across reboot, power loss, and
  firmware update?
  - Open because: no reproduced result. `[Unresolved]`
- **Q:** Is any MI424WR revision compatible with Fios TV One or TV+ behind a third-party
  router?
  - Open because: the source instructs that compatibility not be assumed and records no
    test. `[Unresolved]`
- **Q:** Is the enclosure color a reliable revision indicator, and which colors map to
  which revisions?
  - Open because: the source forbids the inference but does not supply the table.
    `[Unresolved]`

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
| Manufacturer-confirmed | 9 | §1 (4), §2 (4), §11 (1) |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 15 | §1 (1), §2 (4), §4 (1), §6 (1), §7 (5), §11 (3) |
| Unresolved | 70 | §1 (5), §2 (7), §3 (4), §4 (4), §5 (3), §6 (17), §7 (1), §8 (5), §10 (14), §11 (4), §12 (6) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | *Wireless Broadband Router MI424WR rev. I User Manual* | Verizon | No revision printed; **retrieved and inspected** for this revision | Rev I ports, radio standard, WAN and coax LAN, coax frequency plan |
| 2 | Verizon legacy manual, rear panel and specifications | Verizon | Not recorded; **not retrieved** | Early unit ports, 802.11b/g, WAN and coax LAN |
| 3 | Archived C/D/F family manual (third-party mirror) | Third party, mirrored | Not recorded; **not retrieved** | C/D/F 10/100 LAN description |
| 4 | Verizon Rev I manual, page 199 (same document as source 1) | Verizon | See source 1 | Rev I ports, radio, MoCA channels, coax frequency plan |
| 5 | Independent Rev I hardware inventory | Third party | Not recorded | Rev I gigabit WAN |
| 6 | Verizon community: Rev I DHCP and extender configuration | Community | Not recorded | Rev I DHCP disable path |

**Retrieval status.**

- **Source 1 — retrieved and inspected.** The official Verizon MI424WR rev. I user
  manual PDF was downloaded and its text read for this revision. It has no printed
  revision line; its model page reads "MI424WR rev. I". The features and specifications
  pages state a 4-port 10/100/1000 Mbps Ethernet switch, 802.11b/g/n, WAN and LAN MoCA
  interfaces, LAN Ethernet 10/100/1000 Mbps auto-sensing, and MoCA frequencies WAN
  975–1025 MHz (single channel) and LAN 1125–1425 MHz (6 channel).
- **Sources 2 and 3 — identified only, not retrieved.** The legacy-unit manual and the
  C/D/F mirror were not opened. Early-unit and C/D/F facts are community-reported.
- **Source 4 is the same document as source 1** and is not an independent second source.
- **Source 5 — a third-party hardware inventory, not retrieved.** The Rev I gigabit WAN
  claim is not carried as manufacturer-confirmed; the inspected manual documents the LAN
  switch speed but not a separate WAN rate, so that detail is left out of the table.

Quoted basis: the manual lists LAN as 802.11b/g/n, Ethernet and MoCA interfaces; states
"Integrated wired networking with 4-port 10/100/1000 Mbps Ethernet switch"; and its
specifications give "WAN MoCA frequency: 975 MHz - 1025 MHz (single channel)" and "LAN
MoCA frequency: 1125 MHz - 1425 MHz (6 channel)".

No bridging, DHCP, or routing behavior is manufacturer-confirmed in this guide. The
official manual does not name the OEM, so the Actiontec attribution is community-reported.

**What this guide does not know.** The source itself records that Rev G port rates and
MoCA generation, firmware menu paths, MoCA generation by revision, and TV compatibility
remain open. This guide has not supplied values for any of them.

The inspected copy's SHA-256 prefix is recorded in `sources/README.md`; the document itself is not committed. URLs for the other references are not reproduced because none was re-verified.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Verizon MI424WR rev. I manual was retrieved and inspected; the legacy and third-party references were not. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
| 0.1.1 | 2026-12-06 | Correction pass. Behavior, procedure, policy and firmware claims that rested on unretrieved documents were downgraded from Manufacturer-confirmed to Unresolved; hardware specification rows were requalified; section 13 was rebuilt from measured markers. | Preliminary |
| 0.2.0 | 2026-12-06 | Evidence reclassification pass. The (unretrieved) classification abolished; five classifications only. Every claim reassessed individually against documents that were opened; section 14 now states retrieval status in prose; section 13 regenerated from measured markers. | Preliminary |
