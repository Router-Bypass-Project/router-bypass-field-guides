# Optimum Fiber Gateway GR240BG

**Equipment:** Altice Labs FiberGateway GR240BG (FCC equipment class "Fiber Gateway 4x4")
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

The GR240BG is the generation of integrated GPON ONT and residential gateway
that preceded the Wi-Fi 6 models: it terminates the fiber, routes, serves
two-band Wi-Fi, and carries two analog voice ports. Like the GR140DG it cannot be
removed from the optical path without Optimum's cooperation, so a bypass is an
Optimum-provisioned handoff or a gateway replacement.

The interface inventory is Manufacturer-confirmed from the Altice Labs
*FiberGateway User Manual* for the GR240BG, document version 4.1-6, 2018-01,
whose text was extracted and read for this revision (the binary download was blocked, so
no PDF is held and no hash is recorded); the marker is placed on the
statements themselves in section 1. That manual is a supplier
engineering-and-setup document: it does not contain a configuration chapter at
all, so it cannot show a bridge setting either way and does not describe what
Optimum's firmware exposes. Bridge availability, the handoff port, and TV and
voice survival under a bridge are unresolved; the one community claim about a
handoff port is community-level and conflicts with the claim made about the
GR140 series.

**Not field-tested.** Every numbered step is unresolved.

---

## Evidence classification markers

Every claim in this guide ends with one of the following five markers. They are
defined in [`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md).

Marker density rule: put a marker on the smallest unit that carries a fact — a table
cell, a bullet, or a clause stating its own fact. A parent bullet's marker does not
cover a sub-bullet, a table row, or a continuation line.

| Marker name | Meaning | Source required |
|---|---|---|
| Manufacturer-confirmed | see VERIFICATION-STANDARDS.md §1 | see §14 |
| Field-verified | see VERIFICATION-STANDARDS.md §2 | see §14 |
| Independently corroborated | see VERIFICATION-STANDARDS.md §3 | see §14 |
| Community-reported | see VERIFICATION-STANDARDS.md §4 | see §14 |
| Unresolved | see VERIFICATION-STANDARDS.md §5 | see §12 |

**A bibliographic entry is not a source.** Confirming a claim requires an identifiable
official document that was actually opened; naming a document, or recording its title and
pages from earlier research, does not count. Each guide's section 14 states which
documents were inspected and which were only identified.

When in doubt, choose the weaker classification.

---

## 1. Equipment identification

The manual describes an ONT for FTTH delivery that "supports triple-play services
- high speed internet (HSI), voice (VoIP), video (IPTV) and WPS (Wi-Fi Protected
Setup)" [Manufacturer-confirmed] — §2.1 Summary. It is the optical access device
and the router.

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | Altice Labs, S.A. (Aveiro, Portugal) | [Manufacturer-confirmed] |
| Model | GR240BG; FCC equipment class "Fiber Gateway 4x4" | [Manufacturer-confirmed] |
| Device class | Integrated GPON ONT and residential gateway | [Manufacturer-confirmed] |
| Optical WAN | GPON, SC/APC connector (B+/C+), 1490 nm downstream / 1310 nm upstream | [Manufacturer-confirmed] |
| Ethernet | 4x 10/100/1000BASE-T RJ45 with AUTO-MDIX | [Manufacturer-confirmed] |
| Telephone | 2x RJ11 FXS ports | [Manufacturer-confirmed] |
| Wireless | Dual-band; 2.4 GHz 802.11b/g/n 4x4 MIMO; 5 GHz 802.11a/n/ac 4x4 MIMO | [Manufacturer-confirmed] |
| USB | 1x USB 2.0, described for printer/media sharing and 3G/4G backup uplink | [Manufacturer-confirmed] |
| Power | 12 V DC input; supplied adapter 110/230 V AC, 12 V DC 4 A | [Manufacturer-confirmed] |
| Controls | ON/OFF, WPS, INFO | [Manufacturer-confirmed] |
| Management address | Not printed in the inspected manual | [Unresolved] |
| Variant suffixes | Not enumerated in the manual | [Unresolved] |
| Whether this model is still installed by Optimum | Not established | [Unresolved] |

**Identification caution.** This is the older sibling of the GR140DG and looks
similar on a shelf; the two differ in voice-port count (two here, one on the
GR140DG), supported wireless standards (the GR240BG manual prints up to 802.11ac;
the GR140DG manual prints up to 802.11ax), and USB port. The interface
differences are [Manufacturer-confirmed] — each is printed in its own inspected
manual. Read the label rather than the faceplate silhouette. No photograph of
either enclosure was obtained and the manual gives no enclosure drawing.
[Unresolved] — the physical similarity cannot be checked here.

**No management address is documented.** The inspected manual has no WebGUI
chapter and prints no access address [Unresolved] - its table of
contents runs from Setup straight to a short Configuration chapter on OLT-driven
activation and software download. Any claim about a local administrative page on
this model is therefore unsupported here. [Unresolved]

---

## 2. Hardware revisions

| Item | Status | Classification |
|---|---|---|
| Revision list | Not enumerated in the manual | [Unresolved] |
| Hardware version field | Not described in the inspected manual | [Unresolved] |
| Behavior differences between revisions | Not documented | [Unresolved] |
| Relationship to later FiberGateway models | Not documented across manuals | [Unresolved] |

No revision identification method is available for this model from a retrieved
document. Record whatever the label prints. [Unresolved]

---

## 3. Firmware considerations

- No firmware family or release train is named in the inspected manual
  [Unresolved]
- The manual states that a software image is selected for load at restart and
  can be downloaded to the unit; activation and customization are OLT-driven
  [Manufacturer-confirmed] — chapters 5.1 and 5.2.1, "FiberGateway Activation"
  and "Software download from the OLT"
- Whether Optimum's build differs from the supplier generic build [Unresolved]
- Whether any bridge state would survive an OLT-driven update [Unresolved]

Because updates are pushed from the OLT rather than performed locally, a
configuration can change without warning. Record the version before and after
any work. [Unresolved]

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | GPON ONT and router; bypass requires an Optimum-provisioned bridge | [Unresolved] |
| Television | IPTV is a documented service class; Optimum's endpoint dependencies are not documented | [Unresolved] |
| Telephone | Two FXS ports terminate voice on the unit itself | [Manufacturer-confirmed] |
| Voice account behavior on Optimum | Whether provisioned voice survives a bridge | [Unresolved] |

**IPTV is described as a supply-side function.** The manual states that "for the
IPTV service the FiberGateway also behaves like a Layer 2 bridging device,"
using a multicast GEM port and IGMP snooping
[Manufacturer-confirmed] — §2.9 IPTV. That is how IPTV is carried over GPON in
the supplier's product; it is not a LAN-side setting and does not mean a
customer can bridge the LAN. [Unresolved]

**No multigigabit LAN port is documented.** Four 10/100/1000BASE-T ports are
printed and no faster interface appears [Manufacturer-confirmed] — §2.4 and §3.1.2.
A handoff through this gateway is limited to a single Gigabit port.
[Unresolved] — the limit follows from the documented rate; it was not measured.

**Multigigabit claims in community material are not supported.** The underlying research
noted independent reports claiming a faster port on this family. The inspected
manual documents only Gigabit Ethernet. Do not plan for a faster handoff.
[Community-reported] — the faster-port claim is community-level and the manual
does not corroborate it.

---

## 5. Supported network topologies

**Topology A — ISP-provisioned bridge (preferred)**

```
Optimum GPON fiber → GR240BG (bridge provisioned by Optimum)
    → designated Ethernet port → Ethernet → [replacement router WAN] → LAN / APs
```

The fiber and ONT stay; only routing moves. Conditional on Optimum provisioning
it, which is not established. [Unresolved]

**Topology B — Replacement with another Optimum fiber gateway**

```
Optimum GPON fiber → [different Optimum fiber gateway] → Ethernet → [replacement router WAN] → LAN / APs
```

Viable only if Optimum offers a replacement with a bridge or passive handoff.
[Unresolved]

**Topology C — A third-party ONT**

```
Not described.
```

The manual documents no procedure for removing the unit from the optical path,
and registration is OLT-controlled. [Unresolved]

**Do not** connect a second LAN port into the replacement router's LAN.
[Unresolved] — no supported dual-homed configuration is documented, and a loop
would be created.

---

## 6. Bridge mode and router bypass procedures

**No bridge setting can be quoted from this manual.** The inspected document has
no WebGUI or user-configuration chapter; its Configuration chapter covers OLT
activation and software download only
[Unresolved] - table of contents and chapter 5 of the extracted text. A bridge on an
Optimum account, if one exists, is therefore an Optimum provisioning action.
[Unresolved]

**Scope note.** The sequence is the underlying research's *proposed* workflow,
adapted to what is documented. It has not been performed and is [Unresolved]
throughout.

1. Record the model and any suffix from the label, the software version if the
   account portal shows it, the subscribed tier, the PON LINK LED state, current
   port use, every TV endpoint and its connection type, and both telephone
   jacks. Baseline internet, TV and voice first.
   `[Unresolved]` — inventory only; no source states what Optimum asks for.
2. Ask Optimum to confirm, for this model and firmware, whether a bridged or
   BYOR handoff can be provisioned, which LAN port it uses, whether Wi-Fi and
   both voice ports remain, and how it is reversed. Obtain a ticket number.
   `[Unresolved]` — one community claim names LAN 1; that claim is not
   corroborated and conflicts with the GR140-family claim, so it is not used
   to preselect a port.
   [Community-reported]
3. Configure the replacement router's WAN for DHCP, default MTU, no VLAN tag and
   no MAC cloning unless Optimum states otherwise. Choose a LAN subnet that
   cannot collide with the gateway's management network; the management subnet
   for this model is not documented, so record it from the account portal if
   shown.
   `[Unresolved]`
4. Have Optimum enable the handoff. Connect only the designated port to the
   replacement router's WAN and leave the fiber, both voice jacks and every TV
   endpoint as they were. If the link comes up with no lease, stop and re-confirm
   provisioning.
   `[Unresolved]`
5. Compare the replacement router's WAN IPv4 with an externally observed public
   IPv4. A private address means the bridge is not active.
   `[Unresolved]`
6. Record negotiated link speed against the documented 1000BASE-T ceiling and
   against the subscribed tier.
   `[Unresolved]`
7. Test every TV endpoint and both telephone jacks before changing Wi-Fi state.
   Do not disable the gateway's Wi-Fi until any endpoint that uses it has another
   path.
   `[Unresolved]`
8. Confirm the bridge still holds after one coordinated reboot.
   `[Unresolved]`
9. File a field report covering the fields in VERIFICATION-STANDARDS.md §2.
   `[Unresolved]` — none exists for this model.

**Destructive-step safeguards.** Step 4 changes the account's routing profile and
is not performed locally. Step 7 may remove Wi-Fi from endpoints that depend on
it. Neither is reversible by a local reset as far as the inspected manual shows.

**Step 0 — before anything.** Obtain the customer's agreement to a possible
service interruption on internet, TV and both voice lines; confirm Optimum will
restore the original profile; write down the full current configuration.

**ROLLBACK.** Ask Optimum to remove the bridge provision and restore the original
routing profile; restore any changed Wi-Fi state through Optimum; re-run the
baseline tests against the Step 0 record. Do not disconnect the optical
patchcord and do not attempt to reset the unit as a recovery step.
[Unresolved] — no reset procedure is documented for this model.

**STOP CONDITION.** Stop and roll back if (a) no WAN lease appears after the
designated port is confirmed, (b) either telephone jack loses dial tone, or
(c) any TV endpoint loses live service and has no documented alternative path.

**Preserve these warnings from the manual, in substance:**

> - Never look directly into a fiber optic port or connector; eye damage can
>   result. (Manufacturer warning, preserved.)
> - Use only the supplied power kit; a third-party adapter may not operate the
>   unit correctly. (Manufacturer warning, preserved.)
> - Do not obstruct the ventilation grilles; the unit is passively cooled.
>   (Manufacturer warning, preserved.)
> - The device is not designed for outdoor installation. (Manufacturer warning,
>   preserved.)

---

## 7. WAN configuration requirements

These are requirements for the replacement router, not facts about this gateway.

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP | [Unresolved] |
| MTU | Default unless Optimum states otherwise | [Unresolved] |
| WAN VLAN tagging | None known | [Unresolved] |
| PPPoE | Not required for an Optimum fiber account | [Unresolved] |
| MAC cloning | Not required | [Unresolved] |
| IPv6 | Not addressed in the inspected manual | [Unresolved] |
| Link rate | Maximum 1000BASE-T if the handoff is one of the four LAN ports | [Unresolved] |

**What the manual establishes.** The gateway supports NAT/NAPT, a DHCP client
and server, and a PPPoE client internally
[Manufacturer-confirmed] — §3 general features of the 4.1-6 manual. That
describes the gateway's own routing, not a bridged handoff. [Unresolved]

---

## 8. Television and telephone dependencies

- Two RJ11 FXS ports terminate voice on the unit itself
  [Manufacturer-confirmed] — §2.4 and §2.10.2.2.
- The manual documents IPTV as a service class and the gateway's IGMP and
  multicast behavior [Manufacturer-confirmed] — §2.9.
- Whether Optimum's TV endpoints reach service through this gateway's Wi-Fi, a
  LAN port, or a separate path [Unresolved]
- Whether a provisioned bridge leaves the IPTV path intact [Unresolved]
- The WPS button "switches on/off Wi-Fi if pressed for 5 seconds"
  [Manufacturer-confirmed] — §4.1; whether Optimum's build behaves the same
  [Unresolved]
- Alarm-system or medical-alert dependence on either voice jack should be
  confirmed with the customer [Unresolved]

---

## 9. Installation verification

**Checklist status.** Every row is [Unresolved]: no field report exists for this
model, so no item has been observed to pass.

- [ ] Model and suffix, software version (if visible) and Optimum ticket recorded
- [ ] PON LED states recorded before and after
- [ ] Replacement router WAN address compared with the externally observed public IPv4
- [ ] Negotiated link speed recorded against the 1000BASE-T ceiling
- [ ] DNS, wired and wireless internet, and subscribed throughput tested
- [ ] Live TV, guide, on-demand, DVR and every client endpoint tested where subscribed
- [ ] Inbound and outbound calls tested on **both** telephone jacks
- [ ] Persistence check: bridge still active after a coordinated reboot;
      **stop and roll back if it reverted**
- [ ] Version re-read after any OLT-driven update; TV and voice re-tested

---

## 10. Rollback procedures

1. Disconnect the replacement router's WAN.
   [Unresolved]
2. Ask Optimum to remove the bridge provision and restore the original routing
   profile.
   [Unresolved]
3. Restore any changed Wi-Fi state through Optimum.
   [Unresolved]
4. Re-run the baseline tests from Step 0 of section 6.
   [Unresolved]
5. Do not disconnect the optical patchcord and do not reset the unit as a
   troubleshooting step.
   [Unresolved]

---

## 11. Known limitations

- One Gigabit Ethernet ceiling on the handoff if it uses a LAN port
  [Unresolved] - four 10/100/1000BASE-T ports are documented and no faster interface is,
  so the ceiling follows from the documented port rate; it was not measured.
- Community claims of a faster port on this family are not supported by the
  manual. [Community-reported]
- No customer-facing bridge setting is documented anywhere in the supplier
  manual; the bypass depends on Optimum action. [Unresolved]
- No local WebGUI or management address is documented for this model, so local
  diagnostics may be unavailable. [Unresolved]
- Software is pushed by the OLT, so a change can revert without local action.
  [Manufacturer-confirmed] — OLT-driven image download is documented; bridge
  persistence is [Unresolved].
- TV and voice behavior under a bridge is untested. [Unresolved]

---

## 12. Unresolved questions

- **Q:** Does Optimum provision a bridged handoff on the GR240BG, and on which
  firmware?
  - Tried: supplier manual inspected; it has no configuration chapter.
  - Open because: no Optimum document was obtained. [Unresolved]
- **Q:** Which LAN port becomes the handoff?
  - Tried: one community claim names LAN 1; independent material named LAN 4.
  - Open because: the claims conflict and no Optimum source exists.
    [Unresolved]
- **Q:** Is this model still installed by Optimum, or has it been retired in
  favor of the Wi-Fi 6 gateways?
  - Tried: no Optimum equipment list naming the model was obtained.
  - Open because: no inspection. [Unresolved]
- **Q:** Does television work through a bridged GR240BG?
  - Open because: endpoint dependencies are not documented. [Unresolved]
- **Q:** Does voice on both jacks survive a bridge?
  - Open because: termination on the unit is documented; bridged behavior is
    not. [Unresolved]
- **Q:** What is the local management address, if any?
  - Tried: the manual has no WebGUI chapter.
  - Open because: no document states one. [Unresolved]

---

## 13. Evidence classifications

| Classification | Count | Applies to |
|---|---|---|
| Manufacturer-confirmed | 21 | §1 (12), §3 (1), §4 (3), §7 (1), §8 (3), §11 (1) |
| Field-verified | 0 | None |
| Independently corroborated | 0 | None |
| Community-reported | 3 | §4 (1), §6 (1), §11 (1) |
| Unresolved | 66 | §1 (6), §2 (5), §3 (4), §4 (5), §5 (4), §6 (13), §7 (8), §8 (4), §9 (1), §10 (5), §11 (5), §12 (6) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | *FiberGateway User Manual GR240BG* (FCC exhibit copy) | Altice Labs, S.A. | Document Version 4.1-6, 2018-01; 56 pages | Interfaces, GPON parameters, LEDs, safety warnings, power, OLT-driven activation |
| 2 | Community claim of a bridged handoff on LAN 1 (GR240BG) | Community | Not recorded | A single community port claim; conflicts with independent material |
| 3 | Independent guide claiming a LAN 4 handoff and multigigabit capability | Independent guide | Not recorded | The conflicting port claim; not corroborated by any manual |

**Retrieval status.**

- **Source 1 — retrieved in text and inspected.** The Altice Labs
  *FiberGateway User Manual GR240BG*, Document Version 4.1-6, dated 2018-01,
  56 pages, was retrieved. Its cover reads "FiberGateway User Manual / GR240BG /
  Document Version 4.1-6 | 2018-01 Q_PDS_DM_09_V1.2". The interface list (§2.4)
  reads "4x 10/100/1000Base-T … (RJ45 connectors)", "2x FXS channels (RJ11
  connectors)", "MIMO 4x4 @ 2.4GHz … (802.11 b/g/n)", "MIMO 4x4 @ 5 GHz …
  (802.11 a/n/ac)", "1x USB 2.0 Master", and "GPON SC/APC Optical connector
  (B+/C+)". The connector table (§4.1) reads "6 PWR 12V DC Power Supply
  Connector" and "7 PON Equipment Optical port GPON ; SC/APC", and gives the WPS
  and INFO button behavior quoted in §8. The technical specification table
  prints "Primary Power Connection (VDC) 12" and a 120 V AC 60 Hz adapter at
  48 W. The safety warnings quoted in §6 are from §4.4.1. A search of the full
  text for "bridge" returns only the IPTV statement in §2.9. This copy was read
  as extracted text rather than as a verified PDF: the hosting page returned the
  manual's text but the binary download was blocked, so **no SHA-256 is recorded
  for it** and the provenance rests on the FCC filing metadata alone (FCC ID
  2ACJF-FGW-GR240BG, document ID 3734154, document type "Users Manual"). A
  reviewer should re-obtain the PDF before citing any figure from it in a
  document that leaves this repository.
- **Source 2 — identified only, not retrieved as a primary record.** A single
  community claim places the handoff on LAN 1. It is not dated in a reproducible
  way and is not tied to an account outcome recorded here. It is why §6 step 2
  is [Community-reported].
- **Source 3 — identified only, not retrieved.** An independent guide claims a
  LAN 4 handoff and a multigigabit port. It conflicts with source 2 and the
  manual does not corroborate the speed claim. It is recorded so a reader knows
  the conflict exists; it does not support any table row here.

No Optimum document specific to this model was obtained.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the manufacturer manual was read as text, which is why the hardware rows are Manufacturer-confirmed; behavior remains Unresolved. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; supplier manual retrieved and inspected for the first time. | Preliminary |
