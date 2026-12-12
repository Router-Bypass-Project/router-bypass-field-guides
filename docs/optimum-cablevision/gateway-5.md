# Optimum Gateway 5 (Marketing Designation)

**Equipment:** Optimum "Gateway 5" — a marketing designation, not a hardware model number
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

"Gateway 5" is the name Optimum uses in customer-facing material. It is **not** a model
number, and Optimum does not print it on the equipment label. The one place the name is
tied to specific hardware that could be retrieved is Optimum's own Gateway 5 install
guide, whose example label reads **Ubee P/N UBC1322BA00**, with a co-packaged Foxconn
P/N U10C10020, a coax input, an eMTA (voice) interface and two documented Wi-Fi SSIDs.
That is a coax cable gateway, and it is the same hardware family as FG016 (Ubee UBC1322).

**The ceiling of this guide is a hardware identification, not a bypass.** The official
install guide tells you what the box is and how to plug it in; it says nothing about
bridge mode, the handoff port, or whether Optimum will provision either. Everything about
bypass therefore remains an open question. Do not infer a DOCSIS revision, a port speed, a
radio standard or a MoCA capability from the marketing name — the guide does not state any
of them, and this guide does not guess.

**Not field-tested.** Every numbered step is unresolved.

---

## 1. Equipment identification

The name "Gateway 5" appears in Optimum's consumer installation instructions for replacing
an existing gateway `[Manufacturer-confirmed]`. The instructions are a two-page illustrated
sheet, document code **COL0722OPT1322**, marked **© 2022 CSC Holdings, LLC**, and the
"Gateway 5" heading is printed on both the English and Spanish pages.

- **Designation.** "Gateway 5" — marketing name, not a model number `[Manufacturer-confirmed]`
- **Manufacturer (documented units).** Ubee; the label example gives Ubee P/N UBC1322BA00 `[Manufacturer-confirmed]`
- **Co-packaged P/N.** Foxconn U10C10020 appears alongside the Ubee P/N on the label example `[Manufacturer-confirmed]`
- **Access medium.** Coaxial cable connected to the back of the Gateway `[Manufacturer-confirmed]`
- **Readiness indicator.** Top three front-panel lights (POWER, DS/US, ONLINE) solid green `[Manufacturer-confirmed]`
- **Voice interface.** eMTA MAC address printed on the label `[Manufacturer-confirmed]`.
  The source label spells the field "eMTA MAC Addreess"; the spelling is the document's,
  not a transcription error.
- **Wi-Fi.** Two SSIDs printed on the label, one ending in 5G `[Manufacturer-confirmed]`
- **Document revision.** No revision letter printed; document code COL0722OPT1322, © 2022 `[Manufacturer-confirmed]`
- **DOCSIS revision.** Not stated in the document `[Unresolved]`
- **Ethernet port count and speed.** Not stated in the document `[Unresolved]`
- **Radio standard.** Not stated in the document `[Unresolved]`
- **MoCA capability.** Not stated in the document `[Unresolved]`
- **Installed model of an individual unit.** Must be read from the label; other units may differ `[Unresolved]`

**Identification cautions.**

- The label in the install guide is an **example**, with its MAC addresses and SSID
  rendered as XXXXXXXXXX placeholders. It shows what the label format looks like; it
  does not prove every Gateway 5 in service is a UBC1322BA00 `[Unresolved]`.
- "Gateway 5" is a generation name. A unit handed over as "Gateway 5" may be any
  hardware Optimum chose to provision under that name, on any account, at any time
  `[Unresolved]`.
- The suffix BA in UBC1322BA00 is significant: FG016 records that UBC1322BA is
  documented as the variant **without** MoCA, against UBC1322AA with MoCA
  `[Community-reported]`. If that holds, a Gateway 5 as documented here has no MoCA
  path, and the TV consequences follow FG016 rather than this guide `[Unresolved]`.
- Do **not** use the name to look up a datasheet. Use the P/N on the label.

---

## 2. Hardware revisions

- **UBC1322BA00.** Coax input; eMTA voice; two Wi-Fi SSIDs. This is the only hardware the retrieved document ties to the name `[Manufacturer-confirmed]`
- **Any other Gateway 5 hardware.** Not identified. No Optimum document retrieved names one `[Unresolved]`

No revision table for the Gateway 5 designation exists in any document retrieved for
this guide `[Unresolved]`. The designation is not a model line with revisions; it is a name
that Optimum may apply to more than one model over time `[Unresolved]`.

---

## 3. Firmware considerations

- Firmware version in service on any Gateway 5: not stated in any retrieved document
  `[Unresolved]`
- Whether firmware exposes a local bridge setting: not stated `[Unresolved]`
- Whether firmware updates can change how the box behaves after a bypass: not established
  `[Unresolved]`
- The install guide requires no firmware interaction from the customer; it ends at
  SSID selection and, for an Altice One Mini, re-pairing `[Manufacturer-confirmed]`

---

## 4. ISP service compatibility

| Service | Compatibility |
|---|---|
| Internet | Coax service; the document shows a working install flow to SSID selection `[Manufacturer-confirmed]` |
| Television | The install guide names an "Optimum TV Box" and Altice One Mini re-pairing `[Manufacturer-confirmed]` |
| Telephone | The label carries an eMTA MAC address, so the unit has a voice interface `[Manufacturer-confirmed]` |
| All three after a bridge or bypass | Not established `[Unresolved]` |

The television statement here is narrow and should not be overstated: the guide names an
Optimum TV Box as an illustrated network and tells Altice One Mini owners to re-pair the
Mini to the Gateway after replacement `[Manufacturer-confirmed]`. It does **not** say the
TV boxes are fed by the gateway's LAN, by MoCA, or by Optimum's own network
`[Unresolved]`.

---

## 5. Supported network topologies

**Topology A — stock installation (documented)**

```
Optimum coax → Gateway 5 → Wi-Fi SSID (and/or Ethernet) → customer devices
```

This is the only topology the retrieved document describes: connect coax, connect power,
wait for POWER / DS/US / ONLINE solid green, activate, join the SSID
`[Manufacturer-confirmed]`.

**Topology B — ISP-provisioned bridge (proposed, unverified)**

```
Optimum coax → Gateway 5 (bridge, if Optimum provisions it) → designated port → Ethernet → [replacement router WAN] → LAN / APs
```

The model family has an established guide with the full procedure: FG016 (Ubee UBC1322).
Use that once the unit is confirmed as a UBC1322. If the unit is a different model, no
guide in this repository covers it `[Unresolved]`.

**Topology C — replacement (internet-only)**

```
Optimum coax → [customer-owned DOCSIS 3.1 modem] → [replacement router] → LAN / APs
```

The install guide itself tells a customer to unplug the existing equipment and connect the
new gateway, but says nothing about customer-owned modems `[Unresolved]`. Eligibility is
FG018's question, not this guide's.

---

## 6. Bridge mode and router bypass procedures

**Bridge mode.** No retrieved document for this designation establishes that Optimum will
provision a bridge on it, which port becomes the handoff, or whether the gateway keeps
routing voice and TV. A local bridge menu has not been established either `[Unresolved]`.

**Scope note.** The sequence below is the underlying research's *proposed* workflow for an
Optimum gateway, carried forward for continuity. It has not been performed on a Gateway 5.
The one documented model of that name is a UBC1322BA00, so FG016 is the more specific
guide and this procedure is a pointer to it, not a substitute. `[Unresolved]`

**Step 0 — record before touching anything.**

1. Photograph the equipment label and read out the **Ubee P/N** and **Foxconn P/N**
   printed on it. If it reads UBC1322BA00, stop and use FG016 instead.
   `[Unresolved]` - this is a step instruction, not a statement the document makes; the
   sheet shows only an example label with placeholder MAC addresses.
2. Record the MAC addresses on the label (cable RF, eMTA, WAN/MAN), the SSID names, the
   Wi-Fi Pre-Shared Key, the subscribed services, the current cabling and whether a
   telephone is plugged in. Test internet, TV and voice before any change. The label
   fields are as printed; the baseline test is this guide's own requirement, not the
   document's.
   `[Manufacturer-confirmed]`

**Procedure.**

3. Ask Optimum, in writing or with a ticket number, whether bridge mode is available on
   this exact P/N and account, which Ethernet port carries the handoff, and what happens
   to voice and to the TV boxes.
   `[Unresolved]` — nothing retrieved states that any of this is offered.
4. Configure the replacement router's WAN for DHCP, default MTU, no VLAN tag and no MAC
   cloning unless Optimum states otherwise.
   `[Unresolved]` — untested on this hardware.
5. Have Optimum provision the bridge. Connect only the stated port to the replacement
   router's WAN. Leave coax and telephone wiring in place and power the gateway from its
   original outlet.
   `[Unresolved]` — untested; the port is unknown.
6. Confirm the WAN address and compare it with the externally observed public address.
   Investigate private or carrier-grade-NAT addressing rather than assuming double NAT.
   `[Unresolved]` — untested.
7. Do not disable ISP Wi-Fi until the TV boxes and any Altice One Mini are confirmed
   working without it. The install guide requires an Altice One Mini to be re-paired to
   the Gateway after replacement, which is evidence that the Mini expects the gateway
   `[Manufacturer-confirmed]`. Whether the Mini works behind a third-party router is
   `[Unresolved]`.

**STOP CONDITION.** Stop and roll back at step 5 if the ONLINE light does not reach solid
green after the change, if the replacement router never receives a DHCP lease, or if any
subscribed service fails at the baseline retest `[Unresolved]`.

**Troubleshooting.** For an unsteady ONLINE indicator, the documented readiness state is
POWER, DS/US and ONLINE all solid green, which the guide says can take a few minutes
`[Manufacturer-confirmed]`. Nothing beyond that is documented, and no symptom-to-cause
map is published:
`[Unresolved]`.

---

## 7. WAN configuration requirements

| Setting | Requirement |
|---|---|
| Addressing | DHCP is the assumed starting point for a cable handoff `[Unresolved]` |
| MTU | Default `[Unresolved]` |
| WAN VLAN tagging | Not required for the documented coax install; untested in bridge `[Unresolved]` |
| PPPoE | Not required; the service is coax `[Unresolved]` |
| MAC cloning | Not required as far as known `[Unresolved]` |
| Link | Cat5e or better Ethernet to the replacement router `[Unresolved]` |

---

## 8. Television and telephone dependencies

- An "Optimum TV Box" is illustrated as a client of the in-home Wi-Fi
  `[Manufacturer-confirmed]`.
- An Altice One Mini must be re-paired to the Gateway after it is replaced, which suggests
  the Mini is bound to the gateway rather than to the account alone
  `[Manufacturer-confirmed]`.
- Whether either works behind a third-party router: not established `[Unresolved]`.
- Voice is present in hardware (eMTA MAC on the label) `[Manufacturer-confirmed]`; voice
  continuity under a bridge is not established `[Unresolved]`.
- Alarm systems or other devices sharing the voice line should be confirmed with the
  customer before any change `[Unresolved]`.

---

## 9. Installation verification

- [ ] Label photographed; Ubee P/N and Foxconn P/N recorded
- [ ] Unit confirmed as UBC1322BA00, or routed to the correct guide if not
- [ ] ISP ticket number recorded, with the bridge answer in writing
- [ ] Baseline internet, TV and voice observed before any change
- [ ] POWER, DS/US and ONLINE solid green after the change
- [ ] WAN address obtained and compared with the external public address
- [ ] Wired and wireless internet, DNS and subscribed throughput tested
- [ ] Live TV, guide and on-demand tested on every TV box
- [ ] Altice One Mini re-paired if present, and still working
- [ ] Inbound and outbound voice tested on ordinary numbers
- [ ] Persistence check: bridge still active after a coordinated reboot;
      **stop and roll back if it reverted**

---

## 10. Rollback procedures

1. Disconnect the replacement router's WAN cable from the Gateway 5.
   `[Unresolved]`
2. Ask Optimum to restore the original routing configuration on the account.
   `[Unresolved]`
3. Reconnect the original cabling exactly as recorded in step 0, and re-join the original
   SSID. The install guide's own replacement flow ends with re-joining the network and
   re-pairing any Altice One Mini `[Manufacturer-confirmed]`.
4. Retest internet, TV and voice against the baseline.
   `[Unresolved]`
5. Do not return, deregister or factory-reset the gateway. The guide ends by telling the
   customer to return old equipment, not to reset it `[Manufacturer-confirmed]`.

---

## 11. Known limitations

- The designation does not identify the hardware, so any guide written for "Gateway 5" is
  at best conditional on the label `[Unresolved]`
- The one documented unit is the BA variant of UBC1322, recorded elsewhere as the
  version without MoCA
  `[Community-reported]`
- The TV consequence of that variant
  `[Unresolved]`
- Bridge availability, handoff port and voice/TV behavior under bridge are all unknown
  `[Unresolved]`
- No port speeds, DOCSIS revision or radio standard are documented, and this guide does not
  supply them `[Unresolved]`

---

## 12. Unresolved questions

- **Q:** What hardware ships as "Gateway 5" on a current account?
  - Tried: the 2022 install guide and its label example (UBC1322BA00).
  - Open because: the label is an example, and later deployments are not documented.
    `[Unresolved]`
- **Q:** Will Optimum provision bridge mode on a Gateway 5?
  - Tried: nothing retrieved states either way.
  - Open because: no document or field record exists. `[Unresolved]`
- **Q:** Which port is the handoff in bridge mode?
  - Tried: nothing retrieved.
  - Open because: the install guide documents only the coax and power connections.
    `[Unresolved]`
- **Q:** Do the Optimum TV Box and Altice One Mini survive on a third-party router?
  - Tried: the install guide's re-pairing instruction implies a gateway dependency.
  - Open because: implied dependency is not a tested outcome. `[Unresolved]`
- **Q:** Does voice continue when the gateway is bridged?
  - Tried: nothing retrieved.
  - Open because: the eMTA is in the gateway, and no document covers its behavior in
    bridge. `[Unresolved]`
- **Q:** Are port speeds and DOCSIS revision those of UBC1322?
  - Tried: FG016 records them only as community-level figures.
  - Open because: no datasheet was retrieved for either guide. `[Unresolved]`

---

## 13. Evidence classifications

| Classification | Count | Applies to |
|---|---|---|
| Manufacturer-confirmed | 24 | §1 (9), §2 (1), §3 (1), §4 (4), §5 (1), §6 (3), §8 (3), §10 (2) |
| Field-verified | 0 | None |
| Independently corroborated | 0 | None |
| Community-reported | 2 | §1 (1), §11 (1) |
| Unresolved | 50 | §1 (8), §2 (3), §3 (3), §4 (2), §5 (2), §6 (10), §7 (6), §8 (3), §10 (3), §11 (4), §12 (6) |

---

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Optimum "Gateway 5" installation instructions (install or replace a Gateway 5), document code COL0722OPT1322 | CSC Holdings, LLC (Optimum) | No revision letter; code COL0722OPT1322; (c) 2022 | Name, label example (Ubee UBC1322BA00 / Foxconn U10C10020), coax input, three-light readiness, eMTA MAC, two SSIDs, Altice One Mini re-pairing, return-equipment instruction |
| 2 | Earlier working notes for this repository | This project | 2026-12-06 | Prior proposed workflow and the open-item list; superseded by source 1 wherever they differ. Not an evidence source |

**Retrieval status.** Source 1 **was retrieved and inspected** on 2026-12-06 from
`https://www.optimum.net/cdn/static.tvlistings.optimum.net/ool/static/prod/documents/user-guides/Gateway_5_Install_Guide.pdf`
(HTTP 200, two pages, English and Spanish, 536,307 bytes, SHA-256
`78f6d8a6ac9aef94f05a2b62ef361ae7bf33cda0899b0ff3f1db9769091a3b35`). The quoted P/N
appears on the illustrated label on both pages. The document is an illustrated
installation sheet, not a data sheet: it prints no DOCSIS revision, no port list, no
speeds and no radio standard, which is why those rows are Unresolved. The document was
not archived into this repository; a maintainer should archive a copy if it disappears
from that URL. The "business install guide identifies UBC1322" association claimed in
earlier working notes was **not** independently retrieved and is not relied on here.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the Optimum Gateway 5 install sheet was retrieved and inspected; it is an illustrated sheet, not a data sheet. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; Optimum Gateway 5 install guide retrieved and inspected; marketing-designation gap recorded. Not field-certified. | Preliminary |
