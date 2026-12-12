# Altice One / Altice One Mini

**Equipment:** Altice One main unit and Altice One Mini (also sold as Optimum One and
Optimum TV Box)
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.2.0
**Last updated:** 2026-12-06

## Summary

The main Altice One unit combines television and gateway functions in one box. The
Mini is a television endpoint and is **not** independent of the ISP wireless network
— Minis pair to the main unit or to an ISP gateway over WPS.

This makes Altice One a **conditional** deployment, not a straightforward router
bypass. The preferred outcome is to have the ISP separate internet gateway and
television equipment if the account supports it. The fallback is a proposed
ISP-confirmed bridged Ethernet handoff from the main unit. **That handoff has not
been verified.** The third option is to retain ISP routing and use the replacement
router downstream, accepting double NAT.

Do not promise a full router bypass on this equipment.

Those statements are classified in sections 5 and 11, where they appear again with their
markers; this summary carries none.

---

## 1. Equipment identification

| Interface / feature | Field identification | Classification |
|---|---|---|
| Main unit | Record exact model, revision, firmware, coax input, Ethernet ports, HDMI, and telephone connections present | `[Unresolved]` — no official main-unit document was identified or opened |
| Mini | Replacing an Altice One Mini (COL420OPTMINISWAP, opened for this revision) shows an RF coax port, a TV/OUT HDMI port, and an SD card slot | `[Manufacturer-confirmed]`; the same guide's 5 GHz WPS-to-gateway pairing step is `[Community-reported]` |
| Ethernet speeds | Exact model-specific port speeds and bridge handoff are unresolved. Verify the label and the negotiated link | `[Unresolved]` |
| Wireless | Mini setup uses WPS pairing to an ISP gateway or main unit | `[Community-reported]` — the pairing step appears in the inspected Mini replacement guide; it is a procedure, and a second source has not been checked |

**Identification cautions.** "Altice One" and "Optimum One" refer to the same main
unit; "Mini" and "Optimum TV Box" refer to the same endpoint. Model numbers vary by
generation and are not recorded in the source. Do not assume that a unit labeled
Optimum One behaves identically to an Altice-branded unit of a different generation.
`[Unresolved]`

---

## 2. Hardware revisions

Model generations and hardware revisions of the main unit and the Mini are not
enumerated in the source material. This is a significant gap for a device that
combines several functions in one chassis.

- Main unit generation and revision mapping: not documented `[Unresolved]`
- Mini generation and revision mapping: not documented `[Unresolved]`
- Whether any revision exposes a true bridge function: `[Unresolved]`

Record the exact model, revision, and firmware from the label and from the
administrative interface before any work.

---

## 3. Firmware considerations

No firmware version is stated for any behavior in this guide. Because the main unit
is updated by the ISP, the firmware in use may change without the customer's
knowledge, and a bridge handoff that exists today may not exist after an update.

- Firmware version for any behavior in this guide: not recorded `[Unresolved]`
- Persistence of any bridge configuration across ISP firmware updates: `[Unresolved]`

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | Provided by the main unit. Separating it from television requires ISP support | `[Unresolved]` for the integrated design and for separation — no main-unit document was opened |
| Television | Delivered by the main unit and Minis | `[Community-reported]` |
| Telephone | Connections are present on the main unit; exact provisioning not documented | `[Unresolved]` |

---

## 5. Supported network topologies

**Topology A — ISP separates gateway and television equipment (preferred)**

Request an ISP-supported separation of the internet gateway and the television
equipment if the account supports it. `[Unresolved]` — the source recommends this as
the preferred outcome without establishing that Optimum offers it for every account.

**Topology B — Conditional bridged Ethernet handoff (proposed, not verified)**

```
Optimum coax → Altice One → ISP-confirmed bridged Ethernet port → [replacement router WAN] → LAN
```

Minis retain their existing coax connection and ISP pairing. This is a **proposed
configuration, not a verified bridge procedure**. `[Unresolved]`

**Topology C — Retain ISP routing, use replacement downstream (double NAT)**

Either put the replacement router's access points behind the main unit, or put a
downstream router behind the main unit and explicitly accept double NAT. `[Unresolved]`
— "behind the main unit" means on its LAN side, with the main unit still routing; in
neither arrangement does the replacement router supersede the main unit.

Double NAT may affect inbound access, VPNs, and local discovery. It must be accepted
explicitly, not presented as a bypass.

> **Do not promise full router bypass.** On this equipment the achievable outcome is
> frequently partial. (Source warning, preserved.)

---

## 6. Bridge mode and router bypass procedures

**No verified bridge mode exists for this equipment.** Whatever is attempted here is
a request to the ISP, not a configuration the customer can perform alone.

**Prerequisite.** Ask Optimum to confirm, for the exact main unit on the account:

- whether it supports bridge mode while preserving TV and voice,
- which Ethernet port is assigned,
- whether ISP Wi-Fi remains available after bridging.

Record the ticket number and the answer. If bridging is unsupported, request
separate equipment or stop.

### Procedure

**Scope note.** The source calls this a proposed migration decision tree. Each step
below therefore carries its own unresolved marker unless a narrower evidence basis is
stated on the step itself. A sequence that depends on an ISP answer nobody has yet
obtained is not a community-reported procedure; see VERIFICATION-STANDARDS.md
section 4.

1. **Inventory.** Inventory the main unit and every Mini; photograph the labels
   without exposing credentials. Record the internet tier, TV package, phone
   service, coax paths, and current pairing. The inventory is sound
   practice; the checklist itself is proposed.
   `[Unresolved]`
2. **Baseline.** Record live channels, guide, VOD, DVR, apps, remote control, and
   telephone. Record existing WAN and LAN addressing. `[Unresolved]`
3. **ISP confirmation.** Ask Optimum the questions in the prerequisite above. If
   unsupported, use Topology A or C. `[Unresolved]`
4. **Router preconfiguration.** Preconfigure the replacement router's WAN for DHCP,
   default MTU, and no VLAN tag or MAC clone unless the ISP specifies otherwise.
   Avoid overlapping LAN subnets with the main unit. `[Unresolved]` as a step — the
   settings mirror section 7; they have not been applied to this equipment.
   `[Unresolved]`
5. **Activation.** With ISP assistance, activate the approved handoff. Connect only
   the designated port to the replacement router's WAN. Keep all existing TV coax and
   pairing intact. Verify the address, link speed, and internet access.
   `[Unresolved]`

> **Do not remove the main unit or disable its wireless radios until dependencies are
> confirmed.** The Minis pair to it. (Source warning, preserved.)

### Mini recovery

Optimum documents pairing a replacement Mini with WPS — press the WPS button on the
Altice One gateway, or on the Mini itself `[Community-reported]` — in the Mini replacement
guide opened for this revision (§14, source 2). The step is a procedure on an ISP workflow
and has not been reproduced here, so it stays community-reported. Coordinate activation
with Optimum.

> **Do not factory-reset working Minis.** Resetting a paired Mini can require an ISP
> activation step to restore it. (Source warning, preserved.)

> **Do not assume the replacement router's Wi-Fi can replace the proprietary pairing
> workflow.** Mini pairing is an ISP workflow, not a generic Wi-Fi association.
> (Source warning, preserved.)

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP from the ISP-confirmed handoff | `[Unresolved]` — depends on a handoff the ISP has not confirmed |
| MTU | Default | `[Unresolved]` |
| WAN VLAN tagging | None unless the ISP specifies otherwise | `[Unresolved]` |
| PPPoE | Not stated for this service | `[Unresolved]` |
| MAC cloning | None unless the ISP specifies otherwise | `[Unresolved]` |
| LAN subnet | Must not overlap the main unit's LAN | `[Unresolved]` |

These values are intended settings, not observed ones. None of them has been applied
to an Altice One handoff, because no handoff has been confirmed. The table is here so
that a technician can preconfigure the replacement router while waiting on the ISP;
it is not a statement about what the ISP will accept.

---

## 8. Television and telephone dependencies

**Television.** Every Mini depends on the ISP pairing workflow (WPS pairing to the ISP
gateway or main unit) `[Community-reported]` — stated as a procedure in the Optimum Mini
replacement guide opened for this revision (§14, source 2), not independently checked.
This is the same WPS claim as section 1, and it is community-reported in both places. Mini hardware includes RF coax,
HDMI output, and an SD card slot `[Manufacturer-confirmed]` — official Optimum Mini
replacement guide, opened for this revision (§14, source 2). Whether each Mini
continues to operate after a bridge handoff, an ISP firmware update, or a change of
the main unit's wireless state is `[Unresolved]`.

**Remote control and control integration.** Test remote control and any control
system integration (for example, AV or home-control remotes) after any topology
change. `[Unresolved]`

**Telephone.** Where telephone is subscribed, confirm dial tone and inbound and
outbound calls. The physical telephone connections on the main unit are
`[Unresolved]` — no official main-unit document was opened; the provisioning state of the
account's voice service is `[Unresolved]`.

---

## 9. Installation verification

Check each item before leaving the site:

- [ ] WAN address (public / private / CGNAT), negotiated link, and subscribed speed
- [ ] DNS, wired, and wireless clients
- [ ] Gateway restart and WAN recovery
- [ ] Every television: live channels, guide, VOD, DVR playback and recording
- [ ] Mini pairing after restart, remote control, and AV / control system operation
- [ ] Subscribed telephone: inbound and outbound calls; dial tone confirmed
- [ ] TV app and remote DVR where subscribed, with limitations documented

---

## 10. Rollback procedures

1. Disconnect the replacement router's WAN connection.
   `[Unresolved]`
2. Have Optimum restore the original routing and provisioning.
   `[Unresolved]`
3. Reconnect the original cabling.
   `[Unresolved]`
4. Restore the original wireless settings.
   `[Unresolved]`
5. Re-pair Minis only if necessary, using the ISP instructions.
   `[Unresolved]`
6. Repeat the baseline tests from section 6, step 2.
   `[Unresolved]`

Avoid factory resets.

Because the bridge handoff requires ISP involvement on this equipment, rollback also
requires ISP involvement. Plan for that before starting. `[Unresolved]`

---

## 11. Known limitations

- The main unit combines television and gateway functions; it cannot be treated as a
  standalone router. `[Community-reported]`
- Minis are not independent of the ISP wireless network. `[Community-reported]`
- Exact model-specific Ethernet port speeds and bridge handoff behavior are unknown.
  `[Unresolved]`
- The double NAT fallback reduces inbound access, VPN, and discovery function.
  `[Unresolved]`
- Full router bypass may not be achievable on this equipment. `[Unresolved]`

---

## 12. Unresolved questions

- **Q:** Does the main unit support a bridge mode that preserves TV and voice?
  - Tried: the question is framed for the ISP to answer per account; no answer is
    recorded.
  - Open because: availability varies by hardware variant and firmware.
    `[Unresolved]`
- **Q:** Which Ethernet port is assigned to the bridged handoff, and at what
    negotiated speed?
  - Open because: exact port speeds are not documented. `[Unresolved]`
- **Q:** Does ISP Wi-Fi remain available after bridging, and do the Minis continue to
    pair to it?
  - Open because: not tested. `[Unresolved]`
- **Q:** What are the hardware variants and model numbers of the main unit and the
    Mini generations in service?
  - Open because: not enumerated in the source. `[Unresolved]`
- **Q:** What is the television behavior after a bridge handoff — live TV, guide,
    VOD, DVR, and remote DVR?
  - Open because: not tested. `[Unresolved]`
- **Q:** Does Optimum actually offer a separated gateway and television equipment
    configuration on Long Island accounts?
  - Tried: it is the preferred outcome in the source.
  - Open because: no offer or availability evidence is recorded. `[Unresolved]`
- **Q:** Photographs of the main unit ports and the Mini label layout.
  - Open because: deferred by the source, and no third-party photographs are
    included in this release. `[Unresolved]`
- **Q:** Field testing of the complete migration decision tree.
  - Open because: no installation has been documented to the field-verification
    standard. `[Unresolved]`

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
| Manufacturer-confirmed | 2 | §1 (1), §8 (1) |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 7 | §1 (2), §4 (1), §6 (1), §8 (1), §11 (2) |
| Unresolved | 47 | §1 (3), §2 (3), §3 (2), §4 (2), §5 (3), §6 (6), §7 (6), §8 (4), §10 (7), §11 (3), §12 (8) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Optimum Altice One guide | Optimum | Not recorded — title only; **not retrieved** | Integrated service behavior |
| 2 | *Replacing an Altice One Mini* (COL420OPTMINISWAP) | Optimum | Document code COL420OPTMINISWAP; no revision or date printed; **retrieved and inspected** for this revision | Mini hardware (RF coax, TV/OUT HDMI, SD card slot), WPS pairing step |
| 3 | Optimum TV Box self-install guide | Optimum | Not recorded — title only | 5 GHz WPS pairing to an ISP gateway |

Only source 2 was opened; sources 1 and 3 are named only. Links are not fabricated; the
SHA-256 of each document that was actually opened is recorded in `sources/README.md`.

**Retrieval status.**

- **Source 2 — retrieved and inspected.** The official Optimum *Replacing an Altice One
  Mini* PDF was downloaded and read for this revision. It shows, on the back of the Mini,
  an RF coax port, a TV/OUT HDMI port, and an SD card slot, and it walks through a WPS
  pairing step (press WPS on the Altice One gateway, or on the Mini). The hardware ports
  are manufacturer-confirmed; the pairing behavior is community-reported.
Quoted basis: the Mini guide's back-panel steps show an "SD card slot" on the back of
the Mini, an "RF" coax port, and a "TV/OUT HDMI" port, and its pairing step has the user
press the WPS button on the Altice One gateway or on the Mini.

- **Source 1 — identified only, not retrieved.** The main Altice One guide was not
  opened, so no main-unit claim is manufacturer-confirmed.
- **Source 3 — identified only, not retrieved.** The TV Box self-install guide was not
  opened; the WPS pairing claim is community-reported in both section 1 and section 8.

The inspected copy's SHA-256 prefix is recorded in `sources/README.md`; the document itself
is not committed. An official Optimum support page was referenced in the underlying research;
its URL is not reproduced here because it was not re-verified.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Altice One Mini guide was retrieved and inspected; the main Altice One guide and TV Box guide were named only. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
| 0.1.1 | 2026-12-06 | Correction pass. Behavior, procedure, policy and firmware claims that rested on unretrieved documents were downgraded from Manufacturer-confirmed to Unresolved; hardware specification rows were requalified; section 13 was rebuilt from measured markers. | Preliminary |
| 0.2.0 | 2026-12-06 | Evidence reclassification pass. The (unretrieved) classification abolished; five classifications only. Every claim reassessed individually against documents that were opened; section 14 now states retrieval status in prose; section 13 regenerated from measured markers. | Preliminary |
