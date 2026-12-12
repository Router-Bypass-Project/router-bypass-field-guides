# Optimum Fiber Gateway GR140DG

**Equipment:** Altice Labs FiberGateway GR140DG (the inspected manual is titled "User Manual – FGW GR140DG Wi-Fi 6")
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

The GR140DG is an integrated GPON optical network terminal and residential
gateway: it terminates the fiber, routes, serves Wi-Fi 6, and carries one analog
voice port. Because it is also the optical access device, it cannot be removed
the way a cable modem can. A bypass keeps the unit in place and depends on
Optimum provisioning a bridged Ethernet handoff, or on the unit being replaced by
a different Optimum fiber gateway.

The interface inventory in this guide is the strongest evidence the project has
for any Optimum device: it is Manufacturer-confirmed from the Altice Labs user
manual, document version 4.2-2, 2020-10, which was downloaded and read for this
revision. That manual, however, describes the supplier's generic product; what
Optimum's own firmware build exposes to a customer is a separate question and is
not answered by it. The manual documents no bridge or "BYOR" setting anywhere in
its WebGUI chapter.

Everything about bridge availability, the handoff port, television behavior and
voice survival under a bridge is unresolved or rests on a single community
report. The manual was inspected; Optimum's provisioning behavior was not.

**Not field-tested.** Every numbered step is unresolved.

---

## Evidence classification markers

Every claim in this guide ends with one of the following five markers. They are
defined in [`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md).

Marker density rule: put a marker on the smallest unit that carries a fact — a
table cell, a bullet, or a clause stating its own fact. A parent bullet's marker
does not cover a sub-bullet, a table row, or a continuation line.

| Marker name | Meaning | Source required |
|---|---|---|
| Manufacturer-confirmed | see VERIFICATION-STANDARDS.md §1 | see §14 |
| Field-verified | see VERIFICATION-STANDARDS.md §2 | see §14 |
| Independently corroborated | see VERIFICATION-STANDARDS.md §3 | see §14 |
| Community-reported | see VERIFICATION-STANDARDS.md §4 | see §14 |
| Unresolved | see VERIFICATION-STANDARDS.md §5 | see §12 |

**A bibliographic entry is not a source.** Confirming a claim requires an
identifiable official document that was actually opened; naming a document, or
recording its title and pages from earlier research, does not count. Each guide's
section 14 states which documents were inspected and which were only identified.

When in doubt, choose the weaker classification.

---

## 1. Equipment identification

The manual describes an ONT for FTTH delivery that terminates GPON and delivers
high-speed internet, VoIP, IPTV and Wi-Fi to the premises client side
[Manufacturer-confirmed] — chapter 2, Technical Description, of the 4.2-2 manual.
It is therefore an access device and a router in one enclosure, not a modem
behind a separate access device.

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | Altice Labs, S.A. (Aveiro, Portugal) | [Manufacturer-confirmed] |
| Model designation | GR140DG; the manual is titled "User Manual – FGW GR140DG Wi-Fi 6" | [Manufacturer-confirmed] |
| Device class | Integrated GPON ONT and residential gateway | [Manufacturer-confirmed] |
| Optical WAN | GPON, SC/APC connector (B+/C+), 1490 nm downstream / 1310 nm upstream | [Manufacturer-confirmed] |
| Ethernet | 4x 10/100/1000BASE-T RJ45, AUTO-MDIX | [Manufacturer-confirmed] |
| Telephone | 1x RJ11 FXS port | [Manufacturer-confirmed] |
| Wireless | Dual-band concurrent; 2.4 GHz 802.11b 1x1 SISO and 802.11g/n/ax 4x4 MIMO; 5 GHz 802.11a/n/ac/ax 4x4 MIMO; 20/40/80 MHz channels | [Manufacturer-confirmed] |
| USB | 1x USB 3.0 port (the connector table prints "USB 3.0"; the interface list prints "USB 3.1 Type C") | [Manufacturer-confirmed] |
| Power | 12 V DC input; supplied adapter 110/230 V AC, 12 V DC 4 A | [Manufacturer-confirmed] |
| Controls | ON/OFF, RESET, WPS, INFO | [Manufacturer-confirmed] |
| Management address | http://192.168.1.254 with LAN clients served from 192.168.1.64–192.168.1.253 | [Manufacturer-confirmed] |
| Variant differences (GR140DGM and other suffixes) | Not described in this manual | [Unresolved] |
| Optimum build versus generic manual | Whether Optimum's firmware exposes the same menus | [Unresolved] |

**Identification caution.** The manual covers the supplier product. It is not an
Optimum configuration guide, and a second designator, "GR140DGM," appears in
community discussion of the same family; the manual does not explain it and does
not enumerate variants. Record the label and any suffix on the unit itself.
[Unresolved]

**Interface-summary discrepancy.** The interface list in chapter 2 and the
connector table in the setup chapter disagree on the USB port's version and
connector type [Manufacturer-confirmed] — both statements appear in the inspected
manual. Neither matters for a bypass; it is recorded so a technician does not
expect a specific USB device to enumerate. Which is correct for a given unit
[Unresolved].

---

## 2. Hardware revisions

The manual prints a hardware version field on its equipment page, using an
example value [Manufacturer-confirmed] — section 6.1.1 of the 4.2-2 manual.

| Item | Status | Classification |
|---|---|---|
| Revision list | Not enumerated in the manual | [Unresolved] |
| How to read the hardware version from a deployed unit | The WebGUI shows a hardware version field | [Manufacturer-confirmed] |
| Behavior differences between revisions | Not documented | [Unresolved] |
| Optimum-specific hardware variants | Not documented | [Unresolved] |

Record the hardware and software version fields from the WebGUI during any
inventory. [Unresolved] — no revision-dependent behavior is documented for them.

---

## 3. Firmware considerations

- The manual prints a software version example on the equipment page
  [Manufacturer-confirmed] — section 6.1.1.
- The manual does not name a firmware family, a release train, or any
  version-dependent menu path [Unresolved]
- Software is downloaded to the unit by the OLT over OMCI, not by the customer
  [Manufacturer-confirmed] — the software-image sections describe OLT-driven
  image selection and download
- Whether Optimum's build differs from the supplier generic build in what a
  customer can reach locally [Unresolved]
- Whether a bridge state, if provisioned, survives an OLT-driven software update
  [Unresolved]

The OLT-driven update model matters for planning: the gateway can change under
the technician without any local action. Record the software version before and
after any change, and re-test after any update. [Unresolved]

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | GPON ONT and router; bypass requires an Optimum-provisioned bridge | [Unresolved] |
| Television | The manual documents IPTV service over the gateway; what Optimum TV endpoints depend on is not documented | [Unresolved] |
| Telephone | One FXS port terminates voice on the unit itself | [Manufacturer-confirmed] |
| Voice account behavior on Optimum | Whether provisioned voice survives a bridge | [Unresolved] |

**IPTV is a transport description, not a customer menu.** The manual states that
for IPTV the gateway "also behaves like a Layer 2 bridging device," with a
dedicated multicast GEM port and IGMP snooping [Manufacturer-confirmed] —
section 2.4.1.3. That is the supplier's description of how IPTV is carried on
GPON; it does **not** establish that Optimum uses it this way, nor that any
customer can configure a LAN bridge. Reading it as one would be exactly the
inference this guide exists to prevent. [Unresolved]

**No faster-than-Gigabit LAN port is documented.** The manual prints four
10/100/1000BASE-T ports and no other copper data port
[Manufacturer-confirmed] — section 2.4.1.2 of the 4.2-2 manual. A handoff through
this gateway is limited to what a single Gigabit port can carry.
[Unresolved] — the limit follows from the documented port rate; it was not
measured.

---

## 5. Supported network topologies

**Topology A — ISP-provisioned bridge (preferred)**

```
Optimum GPON fiber → GR140DG (bridge provisioned by Optimum)
    → designated Ethernet port → Ethernet → [replacement router WAN] → LAN / APs
```

The fiber and the ONT stay in place; only routing moves. Conditional on Optimum
provisioning it, which is not established. [Unresolved]

**Topology B — Replacement with another Optimum fiber gateway**

```
Optimum GPON fiber → [different Optimum fiber gateway]
    → Ethernet → [replacement router WAN] → LAN / APs
```

Viable only if Optimum offers a replacement that exposes a bridge or passive
handoff. [Unresolved]

**Topology C — A third-party ONT**

```
Not described.
```

The manual gives no procedure for removing the unit from the optical path, and
GPON registration is controlled by the OLT. [Unresolved]

**Do not** connect a second gateway LAN port into the replacement router's LAN.
That would create a loop, and no supported dual-homed configuration is
documented. [Unresolved]

---

## 6. Bridge mode and router bypass procedures

**No bridge setting is documented on this unit.** The inspected manual's WebGUI
chapter lists the Equipment menu as FiberGateway, LAN, WAN, Wi-Fi, Voice and
Television, and contains no bridge, BYOR, or "route to customer router" item
[Manufacturer-confirmed] — chapter 6 of the 4.2-2 manual. A full-text search of
the manual returns the IPTV transport statement and a guest-network bridge name
and nothing else. If a bridge exists on an Optimum account, it is an Optimum
provisioning action, and only Optimum can confirm or perform it. [Unresolved]

**Scope note.** The sequence below is the underlying research's *proposed* workflow,
adapted to what the manual documents. It has not been performed and is
[Unresolved] throughout.

1. Record the model and any suffix from the label, the hardware and software
   version from the WebGUI at http://192.168.1.254, the subscribed tier, the PON
   LINK and PON AUTH LED state, current port use, every TV endpoint and its
   connection type, and every telephone jack. Baseline internet, TV and voice
   before touching anything.
   `[Unresolved]` — inventory only; no source states what Optimum asks for.
2. Ask Optimum to confirm, for this exact model and firmware, whether a bridged
   or BYOR Ethernet handoff can be provisioned, which physical LAN port it uses,
   whether Wi-Fi and the voice port remain, and how it is reversed. Obtain a
   ticket number.
   `[Community-reported]` — community reports say Optimum can provision this
   for the GR140 series; none is an Optimum document and none is tied to a
   ticket recorded here. The port it names is not corroborated.
3. Configure the replacement router's WAN for DHCP, default MTU, no VLAN tag and
   no MAC cloning unless Optimum's instruction states otherwise. Choose a LAN
   subnet other than 192.168.1.0/24 so the gateway's own management address stays
   reachable after the change.
   `[Unresolved]` — the subnet advice follows from the documented management
   address; the WAN settings are general practice, not Optimum instructions.
4. Have Optimum enable the handoff. Connect only the designated port to the
   replacement router's WAN and leave the fiber, the voice wiring and every TV
   endpoint as they were. If the link comes up but no lease arrives, stop and
   re-confirm provisioning before making further changes.
   `[Unresolved]`
5. Compare the replacement router's WAN IPv4 with an externally observed public
   IPv4. A private address means the bridge is not active; do not proceed on the
   assumption that it is double NAT.
   `[Unresolved]`
6. Record negotiated link speed on the handoff port against the documented
   1000BASE-T ceiling and against the subscribed tier. A Gigabit ceiling below a
   multigigabit subscription is a limitation to disclose, not a fault.
   `[Unresolved]`
7. Test every TV endpoint and every telephone jack before deciding whether to
   turn off the gateway's Wi-Fi. If a TV endpoint is fed by the gateway itself,
   do not disable Wi-Fi until it has another path.
   `[Unresolved]`
8. Confirm the bridge still holds after one reboot of the gateway, coordinated
   with Optimum if the account permits.
   `[Unresolved]`
9. Record the outcome in a field report covering the fields in
   VERIFICATION-STANDARDS.md §2.
   `[Unresolved]` — no report exists for this model.

**Destructive-step safeguards.** Step 4 changes the account's routing profile and
is not performed from the device. Step 7 may remove Wi-Fi from endpoints that use
it. Neither is reversed by a local factory reset.

**Step 0 — before anything.** Obtain the customer's agreement to a possible
service interruption on internet, TV and voice; confirm Optimum will restore the
original profile; write down the entire current configuration (suffix, versions,
port map, TV endpoints, voice jacks). No change starts without that record.

**ROLLBACK.** Ask Optimum to remove the bridge provision and restore the original
routing profile. Reconnect the gateway's LAN port to the original topology,
restore any Wi-Fi state through Optimum if it was changed, and re-run the
baseline tests. Do not factory-reset the unit: the manual documents a RESET
button but never states that a reset restores an Optimum profile, and a reset
would not restore a provisioning profile Optimum had removed. [Unresolved]

**STOP CONDITION.** Stop and roll back if (a) no WAN lease appears on the
replacement router after the designated port is confirmed, (b) any telephone jack
loses dial tone, or (c) any TV endpoint loses live service and is not on a
documented alternative path.

**Preserve these warnings from the manual, in substance:**

> Never look directly into a fiber optical port or connector; eye damage can
> result. (Manufacturer warning, preserved.)

> Use only the supplied power kit; a third-party adapter may not operate the unit
> correctly. (Manufacturer warning, preserved.)

> Do not obstruct the ventilation grilles; the unit is passively cooled.
> (Manufacturer warning, preserved.)

> The device is not designed for outdoor installation. (Manufacturer warning,
> preserved.)

---

## 7. WAN configuration requirements

These settings describe the replacement router's WAN. The manual says nothing
about them; they are recorded as requirements to test, not as Optimum facts.

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP | [Unresolved] |
| MTU | Default unless Optimum states otherwise | [Unresolved] |
| WAN VLAN tagging | None known; the manual documents VLAN handling on the PON side only | [Unresolved] |
| PPPoE | Not required for an Optimum fiber account | [Unresolved] |
| MAC cloning | Not required | [Unresolved] |
| IPv6 | The manual documents IPv6 on the WAN interface; behavior on a bridged handoff is unknown | [Unresolved] |
| Link rate | Maximum 1000BASE-T if the handoff is one of the four LAN ports | [Unresolved] |

**What the manual does establish, and does not.** The unit supports a DHCP client
and a static WAN address "enabled by the OLT," and performs NAT/NAPT and PPPoE
client functions internally [Manufacturer-confirmed] — sections 2.4.1.4.3 and 3.
That is about the gateway's own WAN behavior. It says nothing about what a
bridged handoff passes to another router, and it does not prove VLAN tagging is
absent from Optimum's configuration. [Unresolved]

---

## 8. Television and telephone dependencies

- The unit has one RJ11 FXS port, and voice is terminated on the unit itself
  [Manufacturer-confirmed] — section 2.4.1.4.3.
- The manual documents an IPTV service with a "Television" item in the WebGUI
  menu [Manufacturer-confirmed] — section 6.1.1.
- Whether Optimum's TV endpoints reach their service through this gateway's
  Wi-Fi, a LAN port, or a separate path is not documented [Unresolved]
- Whether a provisioned bridge leaves the IPTV multicast path intact
  [Unresolved]
- The front-panel WPS button "switches on/off Wi-Fi if pressed for 5 seconds"
  [Manufacturer-confirmed] — section 4.1 of the 4.2-2 manual
- A community claim that holding INFO for about 15 seconds disables Wi-Fi
  [Community-reported] — a single community claim; neither the 15-second action
  nor an INFO-button Wi-Fi function appears in the inspected manual
- Alarm-system or medical-alert dependence on the voice port should be confirmed
  with the customer before any change [Unresolved]

---

## 9. Installation verification

**Checklist status.** Every row below is [Unresolved]: no field report exists for
this model, so no item has been observed to pass.

- [ ] Model and suffix, hardware version, software version and Optimum ticket recorded
- [ ] PON LINK and PON AUTH LED states recorded before and after the change
- [ ] Replacement router WAN address compared with the externally observed public IPv4
- [ ] Negotiated link speed on the handoff port recorded against the 1000BASE-T ceiling
- [ ] DNS, wired and wireless internet, and subscribed throughput tested
- [ ] Live TV, guide, on-demand, DVR and every client endpoint tested where subscribed
- [ ] Inbound and outbound calls tested on every telephone jack, not just one
- [ ] Persistence check: bridge still active after a coordinated gateway reboot;
      **stop and roll back if it reverted**
- [ ] Software version re-read after any OLT-driven update; TV and voice re-tested

---

## 10. Rollback procedures

1. Disconnect the replacement router's WAN from the gateway.
   [Unresolved]
2. Ask Optimum to remove the bridge provision and restore the original routing
   profile.
   [Unresolved]
3. Restore any Wi-Fi state that was changed, through Optimum if the local page no
   longer permits it.
   [Unresolved]
4. Re-run the baseline tests from step 1 of section 6 against the original
   record.
   [Unresolved]
5. Do not factory-reset the unit and do not disconnect the optical patchcord as a
   troubleshooting step.
   [Unresolved]

---

## 11. Known limitations

- One Gigabit Ethernet ceiling on the handoff if it uses a LAN port
  [Manufacturer-confirmed] — four 10/100/1000BASE-T ports are documented and no
  faster copper port is.
- A multigigabit subscription cannot be delivered at full rate through this
  handoff. [Unresolved] — reasoned from the port rate, not measured.
- No customer-facing bridge setting is described in the supplier manual; the
  bypass depends on Optimum action. [Unresolved]
- Software can be pushed by the OLT without local action, so a change can revert
  without the technician noticing. [Manufacturer-confirmed] — OLT-driven image
  download is documented; that it would revert a bridge is [Unresolved].
- TV and voice behavior under a bridge is entirely untested. [Unresolved]

---

## 12. Unresolved questions

- **Q:** Does Optimum provision a bridged or BYOR handoff on the GR140DG, and on
  which firmware?
  - Tried: supplier manual inspected; no bridge setting appears in it.
    Community reports of Optimum-side provisioning exist but none is tied to a
    ticket or a model confirmation here.
  - Open because: no Optimum document was obtained. [Unresolved]
- **Q:** Which LAN port becomes the handoff in a bridged configuration?
  - Tried: the manual documents LAN 1–4 identically, with no designated
    LAN-side WAN port.
  - Open because: port assignment is a provisioning decision, not a product
    fact. [Unresolved]
- **Q:** Does a bridge survive an OLT-driven software update?
  - Open because: the update mechanism is documented; the persistence behavior
    is not. [Unresolved]
- **Q:** Does Optimum television work through a bridged GR140DG?
  - Open because: the manual documents an IPTV transport, not Optimum's endpoint
    dependencies. [Unresolved]
- **Q:** Does provisioned voice survive a bridge?
  - Open because: voice termination on the unit is documented; its state under
    bridging is not. [Unresolved]
- **Q:** What does the "GR140DGM" designator mean, and does it differ in any way
  that matters?
  - Tried: searched; no official document naming the variant was obtained.
  - Open because: no inspection. [Unresolved]

---

## 13. Evidence classifications

| Classification | Count | Applies to |
|---|---|---|
| Manufacturer-confirmed | 27 | §1 (13), §2 (2), §3 (2), §4 (3), §6 (1), §7 (1), §8 (3), §11 (2) |
| Field-verified | 0 | None |
| Independently corroborated | 0 | None |
| Community-reported | 2 | §6 (1), §8 (1) |
| Unresolved | 59 | §1 (4), §2 (4), §3 (4), §4 (5), §5 (4), §6 (11), §7 (8), §8 (3), §9 (1), §10 (5), §11 (4), §12 (6) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | *User Manual – FGW GR140DG Wi-Fi 6* (FCC exhibit copy) | Altice Labs, S.A. | Document version 4.2-2, 2020-10; 101 pages | Interfaces, GPON parameters, LEDs, WebGUI structure, safety warnings, power |
| 2 | Community discussion of Optimum fiber gateway bridge provisioning | Community | Not recorded | A single community picture of ISP-side provisioning; not an Optimum document |
| 3 | Supplier specification listing for the GR140DG family | Third-party retail site | Not recorded | Nothing; the download returned a different product's manual and was discarded |

**Retrieval status.**

- **Source 1 — retrieved and inspected.** The Altice Labs *User Manual – FGW
  GR140DG Wi-Fi 6*, document version 4.2-2, dated 2020-10, 101 pages, was
  obtained in PDF and read for this revision. Its cover reads "User Manual – FGW
  GR140DG Wi-Fi 6 / GR140DG / Document version 4.2-2 | 2020-10". The interface
  list reads "4x 10/100/1000Base-T … (RJ45 connectors)", "1x FXS channels (RJ11
  connectors)", "1x USB 3.1 Type C", and "GPON SC/APC Optical connector (B+/C+)";
  the connector table reads "17 PWR 12V DC Power Supply Connector" and "18 PON
  Equipment Optical port GPON; SC/APC". The WebGUI introduction gives the access
  address http://192.168.1.254 with a LAN pool of 192.168.1.64–.253. The safety
  warnings quoted in §6 are from section 4.4.1. A search of the full text for
  "bridge" returns only the IPTV statement in section 2.4.1.3 and the guest
  network bridge naming; no customer-facing bridge mode appears. The inspected
  PDF's SHA-256 begins `5d861d68f827acce` and is recorded in `sources/README.md`;
  the document itself is not committed.
- **Source 2 — identified only, not obtained as a primary record.** Community
  reports that Optimum can provision bridge mode on the GR140 series exist. None
  is an Optimum document, none is dated in a reproducible way, and none is tied
  to a specific account outcome recorded here. They are why §6 step 2 carries a
  community marker; they establish nothing about port, TV or voice.
- **Source 3 — retrieved but unusable.** The specification listing's download
  link returned a different product's manual (an appliance). It was discarded and
  supports nothing in this guide; no figure here rests on it.

No Optimum document specific to this model was obtained. Optimum does not appear
to publish one, and its general support site was consulted but contains no
model-specific bridge or handoff page that could be cited.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: the manufacturer manual was retrieved and inspected, which is why the hardware rows in section 1 are Manufacturer-confirmed; behavior remains Unresolved. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; supplier manual retrieved and inspected for the first time. | Preliminary |
