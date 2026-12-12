# Fios TV+ — VMS4100ATV Media Server and Stream TV Endpoints

**Equipment:** Verizon VMS4100ATV (media server), Fios TV+ Stream TV endpoints, optional
Stream TV MoCA adapter
**Service:** Verizon Fios
**Guide version:** 0.2.0
**Last updated:** 2026-12-06

## Summary

Fios TV+ uses a coax-fed media server (VMS4100ATV) and IP-connected Stream TV endpoints that
talk to it over the network rather than over coax directly. The endpoints reach the server over
Wi-Fi or a compatible wired adapter. That makes TV+ the most network-dependent Fios television
product in this directory: the endpoints live on the IP LAN.

The source describes one candidate conversion — an existing G1100 retained as a LAN-to-MoCA
bridge behind a replacement router — and attributes it to a community report, **not** to
Verizon. Substituting a CR1000A/B for the G1100, and standalone MoCA adapter operation, are
both explicitly unverified for TV+. **Do not promise full television or app functionality**
after a topology change.

**Designation warning.** The source itself flags the model designations "VMS4100ATV" and
"Stream TV" as needing verification. Treat the names exactly as the source gives them — they
are recorded here, not confirmed.

Every claim in this summary is classified where it is discussed: the designations and the
candidate conversion in section 5, the unsupported substitutions in sections 5 and 6, and
the functionality warning in section 11. This summary carries no markers.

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

When in doubt, choose the weaker classification.

---

## 1. Equipment identification

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | Verizon | `[Manufacturer-confirmed]` — the setup instructions are a Verizon publication |
| Model | VMS4100ATV | `[Manufacturer-confirmed]` — the designation appears in the inspected setup instructions, which is where the source's "needs verification" note came from |
| VMS4100ATV role | Video media server; coax to a splitter fed from the ONT or coax outlet, plus power | `[Manufacturer-confirmed]` — Step 2 of the setup instructions |
| Servers per subscription | Some TV+ services require two VMS4100ATV units, each on an open splitter port | `[Manufacturer-confirmed]` — stated in Step 2 |
| Endpoint | Fios TV+ device — HDMI to the TV, own power adapter; Do not power it from the TV's USB port | `[Manufacturer-confirmed]` — Step 3 |
| Endpoint network | Connects over Wi-Fi automatically during setup; WPS pairing is the documented fallback | `[Manufacturer-confirmed]` for the setup path; whether a wired adapter replaces it is `[Unresolved]` |
| Optional wired option | Stream TV MoCA adapter; exact adapter and endpoint compatibility to be confirmed | [Unresolved] — not mentioned in the inspected setup instructions |
| Router | Verizon router, WAN Ethernet to the ONT, powered 10 minutes before TV setup; retain the original | `[Manufacturer-confirmed]` — Steps 1A–1C |
| Hardware revisions | Not recorded | [Unresolved] |
| Ethernet link rates | Not verified | [Unresolved] |
| Endpoint adapter revisions | Not verified | [Unresolved] |

**Basis of the Manufacturer-confirmed rows.** The Verizon *Fios TV+ setup instructions* were
retrieved and read for this revision; their SHA-256 prefix is recorded in `sources/README.md`.
They are © 2024 Verizon, form 01-24. Quoted basis: "Connect one of the provided coax cables to a
coax wall outlet or the coax port on the ONT... to the IN port of the provided splitter", "Use
the other two provided coax cables to connect the Video Media Server (VMS) and the router to the
splitter", "Some Fios TV services require two VMS4100ATV units", "Connect the HDMI cable from the
Fios TV+ device to your TV. ... Do not plug the USB cable into your TV for power", and "press and
hold the WPS on your router for 6 seconds".

What the document does not settle: no Ethernet or MoCA link rates are printed, no hardware
revisions are listed, and the optional Stream TV MoCA adapter is not mentioned at all. Those
remain Unresolved, and no routing behavior is Manufacturer-confirmed.

**Record on site:** exact model, hardware revision, firmware, the port labels, and the endpoint
adapter model. These are what a later field verification will need, and what the source says is
missing. [Unresolved]

**Identification caution.** VMS4100ATV is **not** the VMS4100 used with Fios TV One. The two
are different products with different endpoint designs — TV One Minis can be coax-fed, TV+
endpoints are IP-only. Do not apply
[`vms4100-ipc4100.md`](vms4100-ipc4100.md) to TV+ equipment.
[Unresolved] — the distinction is clear from the source's descriptions, but the model
designations themselves are unconfirmed.

---

## 2. Hardware revisions

- VMS4100ATV revision list: not documented [Unresolved]
- Stream box revision list: not documented [Unresolved]
- MoCA adapter revision list: not documented [Unresolved]

The source lists "exact port rates" and "endpoint adapter revisions" as outstanding.
[Unresolved]

---

## 3. Firmware considerations

- Firmware version for any behavior here: not stated [Unresolved]
- "Firmware persistence" is listed by the source as outstanding [Unresolved]
- The endpoint network-setup menu path is reported by a community procedure and the source
  warns firmware may differ [Unresolved]

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | ONT Ethernet to the replacement router's WAN, DHCP | [Unresolved] |
| Television | TV+ endpoints depend on IP connectivity to the VMS4100ATV; full function is not guaranteed | [Unresolved] |
| Television, official app limits | Verizon limits channel and DVR features in the TV Home app when a non-Verizon router is in use | [Unresolved] |
| Telephone | Verify subscribed ONT voice | [Unresolved] |

**The official app limitation is the one policy statement the source attributes to Verizon
directly**, citing the TV Home app FAQ. It is still only [Unresolved] here because that FAQ
was not opened: the sentence is the source's paraphrase, not a quotation.

---

## 5. Supported network topologies

The source gives one candidate architecture. It is a community-documented design, not a
Verizon certificate.

**Topology A — G1100 retained as LAN-to-MoCA bridge (candidate)**

```
Internet:        ONT Ethernet ──────────→ [replacement router WAN] (DHCP)
Coax:            ONT coax ─→ compatible splitter ─→ VMS4100ATV
                                                 └─→ retained G1100 (LAN-to-MoCA bridge)
IP network:      [replacement router LAN] ─→ G1100 LAN   (G1100 WAN unused, DHCP disabled)
Endpoints:       [replacement router AP] or compatible wired adapter,
                 on the same TV LAN as the MoCA bridge ─→ Stream TV boxes
```

- Internet row: [Unresolved]
- Coax row: Verizon documents the shared coax splitter arrangement in the inspected setup
  instructions `[Manufacturer-confirmed]`; whether that arrangement survives a topology change
  is [Unresolved]
- IP network row: the G1100 bridge is community documented [Community-reported]
- Endpoints row: Wi-Fi or a compatible adapter; adapter compatibility is not established
  [Unresolved]

**Ruled out — inbound forwarding reproduction.** The community procedure also copies
forwarding and triggering rules from the old configuration. The source deliberately excludes
that from its own procedure: if essential features fail, restore the original topology instead
of exposing inbound services without a separate security review. [Unresolved]

**Ruled out — CR1000A/B substitution.** Substituting a CR1000A or CR1000B for the G1100 has not
been tested for TV+ and must not be assumed to work because the CR1000A guide's TV section
describes something similar. [Unresolved]

**Ruled out — standalone MoCA adapter.** Standalone adapter operation is listed as unverified
for TV+. [Unresolved]

---

## 6. Bridge mode and router bypass procedures

**There is no bridge mode for the VMS4100ATV or the Stream TV endpoint.** They are television
devices. The only bridge in this guide is the retained G1100 acting as a LAN-to-MoCA bridge.

### 6.1 Preflight and activation

1. Confirm the subscription, the number of servers and endpoints, existing DVR and app
   functionality, and ONT Ethernet service.
   [Unresolved]
2. Photograph the wiring and export the router configuration if the router can export one.
   [Unresolved] — whether the installed Verizon router can export a configuration is not
   stated.
   [Unresolved]
3. Activate and test **all** television equipment in the original Verizon topology **before**
   migration. Verizon documents the shared coax splitter arrangement.
   [Unresolved] — the requirement is clear; the activation itself was not reproduced
4. Record the current IP addressing, DHCP reservations, Wi-Fi settings, and any existing
   forwarding rules for reference. Do not automatically reproduce the inbound rules.
   [Unresolved]
5. Preconfigure the replacement router's WAN for DHCP, and a TV LAN with DHCP enabled. Keep
   endpoints and the MoCA bridge on the same LAN initially; defer segmentation until baseline
   operation is established.
   [Unresolved]

### 6.2 Candidate G1100 conversion

**Scope note.** This follows the community procedure the source cites. It has not been
performed and recorded for this guide. It is not a Verizon-certified procedure, and the source
says so.

> **Do not disable the G1100 DHCP server without recording its management address, DHCP pool,
> and whether that address is DHCP-assigned.** Once DHCP is off, the only way back into the
> G1100 is a static address on the recorded subnet. This is the same trap the CR1000A guide
> documents in its step 0, and it is the one step that can strand a technician with no
> management access.

1. Disconnect the G1100 from WAN and isolate it from the production LAN while editing. Assign
   it an unused management IP on the intended replacement-router subnet, outside the dynamic
   DHCP pool. Record that address.
   [Unresolved]
2. Disable the G1100 DHCP server; retain the Ethernet-to-coax LAN bridge. Disable Wi-Fi only
   after confirming the endpoints can use the replacement network.
   [Unresolved] — persistence across reboot is untested (U2 in the register)
3. Power down the TV endpoints and the VMS. Move the ONT Ethernet to the replacement router's
   WAN. Connect the replacement router's LAN to the G1100's LAN; leave the G1100 WAN unused.
   Preserve all coax connections.
   [Unresolved]
4. Start the replacement router, then the G1100, then the VMS. Wait for the server to be ready
   before powering the endpoints. Verify addresses, and confirm the replacement router is the
   **only** DHCP server on the LAN.
   [Unresolved]
5. On each Stream TV endpoint, use network setup to join the intended Wi-Fi or connect a
   compatible wired adapter. The community procedure reports Settings > Network Status >
   Network Setup; firmware may differ.
   [Unresolved] — the menu path is community-reported, the menu contents are not, and they
   are firmware-dependent.
   [Unresolved]

**Preserve these warnings from the source, in substance:**

> If essential features fail, restore the original topology rather than exposing inbound
> services without a security review. (Source warning, preserved.)

> Avoid loops from redundant coax and Ethernet paths. (Source warning, preserved.)

> Avoid factory resets unless directed by support. (Source warning, preserved.)

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP | [Unresolved] |
| MTU | Not stated | [Unresolved] |
| WAN VLAN tagging | Not stated | [Unresolved] |
| PPPoE | Not required | [Unresolved] |
| MAC cloning | Not stated | [Unresolved] |
| IPv6 | Not stated | [Unresolved] |

The source states only "ONT Ethernet to the replacement router WAN, DHCP" without discussing the other settings for TV+. Nothing
here is backed by a report, so none of it reaches Community-reported.

---

## 8. Television and telephone dependencies

### 8.1 Media distribution

- VMS4100ATV is coax-fed from the shared ONT distribution [Unresolved]
- Some subscriptions require two servers [Unresolved]
- Verizon documents the shared coax splitter arrangement [Unresolved]
- **Whether TV and app functions survive the topology change: not established.**
  [Unresolved]

### 8.2 Endpoints

- Stream TV endpoints are IP-connected, over Wi-Fi or a compatible wired adapter
  [Unresolved]
- Adapter and endpoint compatibility is to be confirmed [Unresolved]
- Endpoint reconnection after a reboot of the bridge or the router: test required
  [Unresolved]

### 8.3 App and remote DVR

- Verizon limits channel and DVR features in the TV Home app with non-Verizon routers
  [Unresolved]
- Remote DVR was unresolved in the community bypass report the source cites [Community-reported]
- Disclose limitations and record customer acceptance [Unresolved]

### 8.4 Telephone

- Verify subscribed ONT voice after the change [Unresolved]

---

## 9. Installation verification

Acceptance checklist from the source, with a persistence check added.

- [ ] **WAN:** replacement router WAN address recorded, negotiated link speed, internet and DNS
- [ ] **DHCP:** exactly one DHCP server on the TV LAN; lease table inspected
- [ ] **Live TV:** all subscribed channels, guide, VOD, and channel changes at **every**
      endpoint
- [ ] **DVR:** local recording and playback, multiroom playback, remote DVR, and the TV Home app
- [ ] **AV:** HDMI/AV switching, audio formats, and control-system operation
- [ ] **Reboot:** power cycle the VMS, the endpoints, and the bridge, then confirm **DHCP is
      still disabled on the bridge**
- [ ] **Persistence check:** after a full power loss, the G1100 DHCP is still disabled and every
      endpoint reconnects to the replacement network
- [ ] **Server count:** the number of servers installed matches the subscription
- [ ] **ONT voice:** subscribed voice service verified
- [ ] **Customer acceptance:** any limitation recorded and accepted in writing
- [ ] **Baseline:** original router configuration and coax layout recorded

---

## 10. Rollback procedures

1. Disconnect the replacement router from the ONT and from the bridge.
   [Unresolved]
2. Restore the original Verizon router configuration.
   [Unresolved]
3. Restore the original ONT Ethernet connection and the original coax and Wi-Fi settings.
   [Unresolved]
4. Restart the router, then the VMS, then the endpoints, in that order.
   [Unresolved]
5. Verify all baseline services.
   [Unresolved]
6. Contact Verizon if activation or service recovery fails.
   [Unresolved]

**If the G1100 was reconfigured as a bridge**, re-enable its DHCP server and restore its LAN
address and pool before step 4. The menu path is not verified. [Unresolved]

Avoid factory resets unless directed by support. [Unresolved] — the source states the
prohibition; it does not say what a reset removes on a provisioned TV+ server.

---

## 11. Known limitations

- Full television and app functionality after a topology change is not guaranteed.
  [Unresolved]
- The VMS4100ATV and Stream TV designations are unverified as written. [Unresolved]
- Standalone MoCA adapter operation for TV+ is not established. [Unresolved]
- CR1000A/B substitution for the G1100 bridge is untested for TV+. [Unresolved]
- G1100 DHCP persistence is untested. [Unresolved]
- Firmware persistence is untested. [Unresolved]
- Exact port rates are unknown. [Unresolved]
- Endpoint adapter compatibility is not established. [Unresolved]
- Verizon limits channel and DVR features in the TV Home app with non-Verizon routers.
  [Unresolved]
- Remote DVR parity is not established. [Community-reported]
- No field validation exists for this equipment. [Unresolved]

---

## 12. Unresolved questions

- **Q:** Are "VMS4100ATV" and "Stream TV" the correct, current product designations?
  - Tried: recorded exactly as the source names them; the source flags verification needed.
  - Open because: no Verizon document was retrieved to confirm the naming. [Unresolved]
- **Q:** Does a standalone MoCA adapter work for TV+ endpoints and the VMS4100ATV?
  - Tried: listed as a candidate.
  - Open because: unverified for TV+. [Unresolved]
- **Q:** Does a CR1000A or CR1000B work in place of the G1100 as the LAN-to-MoCA bridge?
  - Tried: the CR1000A guide describes a similar bridge for TV One.
  - Open because: TV+ compatibility is explicitly unverified. [Unresolved]
- **Q:** Which endpoint adapter models are compatible with the Stream TV box?
  - Open because: adapter and endpoint compatibility is to be confirmed. [Unresolved]
- **Q:** Does a DHCP-disabled G1100 stay disabled across reboot, power loss, and firmware
  update?
  - Open because: no persistence test exists. [Unresolved]
- **Q:** Do remote DVR and the TV Home app reach parity?
  - Tried: the community report could not resolve remote DVR; Verizon limits app features.
  - Open because: neither has been tested behind this topology. [Unresolved]
- **Q:** What are the exact Ethernet link rates and port labels?
  - Open because: not verified. [Unresolved]
- **Q:** Do firmware updates break the bridge or the endpoint pairing?
  - Open because: firmware persistence is outstanding. [Unresolved]
- **Q:** What does Verizon's activation require of the router, and can TV+ be activated without
  the Verizon router?
  - Open because: the source requires activation in the original topology and does not test
    otherwise. [Unresolved]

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
| Manufacturer-confirmed | 8 | §1 (7), §5 (1) |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 3 | §5 (1), §8 (1), §11 (1) |
| Unresolved | 80 | §1 (7), §2 (4), §3 (3), §4 (5), §5 (6), §6 (12), §7 (6), §8 (10), §10 (8), §11 (10), §12 (9) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | *Fios TV+ setup instructions* | Verizon | © 2024 Verizon, form 01-24; **retrieved and inspected** for this revision | Router setup, splitter topology, VMS4100ATV count, endpoint HDMI/power, WPS setup path |
| 2 | G1100 / own-router procedure (community report) | Community | Not recorded | G1100 LAN-to-MoCA bridge, network-setup menu path, remote-DVR status |
| 3 | Fios TV Home app FAQs | Verizon | Not recorded; **not opened** | App limitations with non-Verizon routers |
| 4 | Stream TV adapter discussion (community, with a Verizon staff update) | Community and Verizon staff | Not recorded | Endpoint adapter compatibility question |

**Retrieval status.**

- **Source 1 — retrieved and inspected.** The official Verizon *Fios TV+ setup instructions*
  PDF was downloaded and read for this revision. It is © 2024 Verizon, form 01-24. It is the
  basis for every Manufacturer-confirmed row in section 1: the router's Ethernet WAN to the
  ONT with a 10-minute wait before TV setup, the splitter fed from the ONT or a coax outlet
  with the VMS and router on it, the optional second VMS4100ATV, and the endpoint's HDMI and
  power adapter with a Wi-Fi/WPS setup path. No link rates, revisions or routing behavior are
  printed in it.
- **Source 3 — identified only, not opened.** The Fios TV Home app FAQ was not opened; every
  app-limitation claim rests on it and is community-reported or unresolved.
- **Source 2 — community report, not opened.** The G1100 LAN-to-MoCA procedure is
  community-reported, not Verizon-certified.

The source marks adapter compatibility as needing verification, and lists "exact port rates,
firmware persistence, standalone adapter and CR1000A/B compatibility, and field validation" as
outstanding. None of that is in the inspected setup instructions.

Source 4 is a community discussion with a Verizon staff update — the source does not say what
the staff update established, and this guide does not infer it. It is cited only as the reason
the adapter compatibility question is open.

**Designation notice.** The guide title and every model reference in it reproduce the source's
own wording, including the "VMS4100ATV" and "Stream TV" designations the source flags as
needing verification. They are not asserted as confirmed here.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Verizon Fios TV+ setup instructions were retrieved and inspected; the app FAQ was not opened and the community items were not. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
| 0.1.1 | 2026-12-06 | Correction pass. Behavior, procedure, policy and firmware claims that rested on unretrieved documents were downgraded from Manufacturer-confirmed to Unresolved; hardware specification rows were requalified; section 13 was rebuilt from measured markers. | Preliminary |
| 0.2.0 | 2026-12-06 | Evidence reclassification pass. The (unretrieved) classification abolished; five classifications only. Every claim reassessed individually against documents that were opened; section 14 now states retrieval status in prose; section 13 regenerated from measured markers. | Preliminary |
