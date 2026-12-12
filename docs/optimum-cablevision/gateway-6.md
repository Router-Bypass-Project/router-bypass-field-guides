# Optimum Gateway 6 (Coax and Fiber)

**Equipment:** Optimum "Gateway 6" — a designation covering two different front-panel
classes, at least one of which is a coax gateway; not a single hardware model
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

Optimum's own extender installation page distinguishes **"Optimum Gateway 6 — with six
lights"** from **"Optimum Fiber Gateway 6 — with ten lights"**. That is the only
manufacturer statement retrieved for this designation, and it is a *counting* distinction,
not a specification. Nothing retrieved names the manufacturer, the model number, the DOCSIS
revision, the port layout, the radio standard or the handoff port of either box.

This guide therefore does one thing properly: it tells a technician how to tell which box
they are looking at, using evidence Optimum publishes. Every capability question
afterwards is an open question. The fiber member of the pair is the subject of FG025 when
shipped as the Max. The coax member has no model-level guide tied to the Gateway 6 name, though
the UBC1338 in the Ubee UBC13xx family now has one: see [`ubc1338.md`](ubc1338.md).
Whether that guide covers the box you are holding depends on the label, not on the
Gateway 6 name.

**Not field-tested.** Every numbered step is unresolved.

---

## 1. Equipment identification

- **Designation.** "Optimum Gateway 6" — consumer name `[Manufacturer-confirmed]`
- **Front-panel distinction.** Gateway 6 has six lights `[Manufacturer-confirmed]`
- **Fiber sibling.** "Optimum Fiber Gateway 6" has ten lights `[Manufacturer-confirmed]`
- **Source document.** Optimum "Extender 6 Install" page, gateway picker `[Manufacturer-confirmed]`
- **Manufacturer.** Not named in any retrieved source `[Unresolved]`
- **Model number.** Not named in any retrieved source `[Unresolved]`
- **Coax versus fiber.** Optimum's picker separates Gateway 6 from Fiber Gateway 6; whether "Gateway 6" is always coax is not stated `[Unresolved]`
- **DOCSIS revision.** Not stated `[Unresolved]`
- **Ethernet port count and speed.** Not stated `[Unresolved]`
- **Radio standard.** Not stated `[Unresolved]`
- **Telephone ports.** Not stated `[Unresolved]`
- **MoCA.** Not stated `[Unresolved]`
- **Management address.** Not stated `[Unresolved]`

**Identification cautions.**

- **Count the lights before anything else.** Six lights, front panel, is Optimum's own
  published marker for Gateway 6; ten lights is Fiber Gateway 6
  `[Manufacturer-confirmed]`. This is the only discriminator obtained from a
  manufacturer source.
- The picker pairs the Gateway 6 entry with an image file named in a way that suggests
  "Gateway 1326". That is a **filename on Optimum's web server**, not a specification, and
  it is not reproduced here as a model number `[Unresolved]`. Do not record "1326" from
  it; read the label on the unit.
- "Gateway 6", "Fiber Gateway 6", "Fiber Gateway 6 Max" and any "6E" wording are
  different designations. This guide covers the first two; FG025 covers the Max. Whether
  Gateway 6 is a coax-only box is not stated by Optimum in the material retrieved
  `[Unresolved]`.
- Community material puts several model numbers in play for boxes sold as Gateway 6,
  including Ubee UBC13xx and UBC1330 figures `[Community-reported]`. These are
  **unverified for this guide** and are recorded only so a technician knows what to check
  on the label, not as fact.
    **UBC1338 is now documented separately** - [`ubc1338.md`](ubc1338.md) - including a firsthand
    account of Optimum enabling bridge mode remotely. That guide does not establish that a box sold
    as Gateway 6 *is* a UBC1338; check the label.

---

## 2. Hardware revisions

- **Gateway 6 (six lights).** Distinct front-panel light count, named in Optimum's extender page gateway picker `[Manufacturer-confirmed]`
- **Fiber Gateway 6 (ten lights).** Distinct front-panel light count, named in the same picker `[Manufacturer-confirmed]`
- **Any hardware revision beneath either name.** Not enumerated. No document retrieved `[Unresolved]`

---

## 3. Firmware considerations

- Firmware family or version for either box: not stated in any retrieved document
  `[Unresolved]`
- Whether firmware exposes a bridge setting locally: not stated `[Unresolved]`
- Whether a bridge, once provisioned, survives a firmware update: not established
  `[Unresolved]`
- The only firmware-adjacent behavior documented is the extender pairing path. Optimum's
  page states it in words: press the WPS button on the gateway, the WPS light will
  blink, then press the WPS button on the extender for two seconds `[Manufacturer-confirmed]`
  - quoted from the Extender 6 install page. That page carries no printed revision and is
  dated by retrieval only, so it is the page's wording rather than a versioned manual.

---

## 4. ISP service compatibility

| Service | Compatibility |
|---|---|
| Internet | Purpose of both boxes `[Manufacturer-confirmed]` |
| Television | Not addressed in any retrieved document `[Unresolved]` |
| Telephone | Not addressed in any retrieved document `[Unresolved]` |
| Either after a bridge or bypass | Not established `[Unresolved]` |

---

## 5. Supported network topologies

**Topology A — stock installation (documented only as far as pairing)**

```
Optimum service → Gateway 6 (or Fiber Gateway 6) → Wi-Fi → Extender 6 and customer devices
```

Optimum's extender page is an Extender 6 pairing walkthrough that begins by asking which
gateway the customer has; it documents no interface, no port and no ISP settings
`[Manufacturer-confirmed]`.

**Topology B — ISP-provisioned bridge (proposed, unverified)**

```
Optimum service → Gateway 6 (bridge, if Optimum provisions it) → designated port → Ethernet → [replacement router WAN] → LAN / APs
```

`[Unresolved]` — no port, no bridge path, and no statement that a bridge is offered.

**Topology C — replacement (coax, internet-only)**

```
Optimum coax → [customer-owned DOCSIS 3.1 modem] → [replacement router] → LAN / APs
```

Eligibility and procedure belong to FG018. This guide does not extend them to Gateway 6
accounts, because whether a Gateway 6 account is on coax DOCSIS at all is unresolved
`[Unresolved]`.

---

## 6. Bridge mode and router bypass procedures

**Bridge mode.** Nothing retrieved establishes a bridge on either box, the handoff port,
or what remains routed. A local bridge menu is not established `[Unresolved]`.

**Scope note.** The sequence below is the underlying research's *proposed* workflow. It has
not been performed on either box and it is deliberately thin, because the identification
work has to happen first. `[Unresolved]`

**Step 0 — identify before touching anything.**

1. Count the front-panel lights. Six means Optimum's "Gateway 6"; ten means "Fiber
   Gateway 6". Record which, and record the label verbatim — manufacturer, model, P/N,
   S/N and MAC addresses.
   `[Manufacturer-confirmed]` — the light counts are Optimum's own distinction.
2. Record the firmware, the subscribed services, the current service medium (coax at the
   wall, or optical termination), every TV endpoint and its connection type, the Wi-Fi
   SSID list, and baseline speeds. Test internet, TV and voice before any change.
   `[Unresolved]` — the fields are this guide's requirement, not the document's.

**Procedure.**

3. Ask Optimum, with a ticket number, whether bridge mode is available on this exact
   designation and account, and which port carries the handoff.
   `[Unresolved]` — no document retrieved says a bridge is offered on either box.
4. Configure the replacement router's WAN for DHCP, default MTU, no VLAN tag and no MAC
   cloning unless Optimum states otherwise.
   `[Unresolved]` — untested.
5. If Optimum confirms a bridge, connect only the stated port to the replacement router's
   WAN and leave the TV and telephone wiring in place.
   `[Unresolved]` — untested; port unknown.
6. Verify the WAN lease, the negotiated link rate and DNS. Compare the WAN address with
   the externally observed public address; investigate private or carrier-grade-NAT
   addressing rather than assuming double NAT.
   `[Unresolved]` — untested.
7. Leave ISP Wi-Fi running until every Extender 6 and TV endpoint is confirmed working
   without it. Optimum's Extender 6 pairing walkthrough assumes the gateway is present;
   that the extender depends on the gateway is a reading of Optimum's pairing
   instructions, not a tested outcome.
   `[Community-reported]`

**STOP CONDITION.** Stop and roll back at step 5 if no DHCP lease appears on the
replacement router, if the link negotiates below the subscribed tier in a way the account
does not explain, or if any subscribed service fails at the baseline retest
`[Unresolved]`.

---

## 7. WAN configuration requirements

| Setting | Requirement |
|---|---|
| Addressing | DHCP is the assumed starting point `[Unresolved]` |
| MTU | Default `[Unresolved]` |
| WAN VLAN tagging | None assumed; untested `[Unresolved]` |
| PPPoE | Not required as far as known `[Unresolved]` |
| MAC cloning | Not required as far as known `[Unresolved]` |
| Link | Cat6 or better for fiber tiers above 1 Gbps; Cat5e minimum otherwise `[Unresolved]` |

---

## 8. Television and telephone dependencies

- No retrieved Optimum document lists the TV endpoints, the Mini pairing rules or the
  voice interfaces for either Gateway 6 box `[Unresolved]`.
- The only gateway-bound behavior documented is Extender 6 pairing, which the picker
  page walks a customer through with "go near to Gateway" imagery
  `[Manufacturer-confirmed]`.
- Legacy Cablevision TV equipment is FG019; Altice One and Mini are FG020. Whether either
  family appears on a Gateway 6 account is account-specific and not established
  `[Unresolved]`.

---

## 9. Installation verification

- [ ] Light count recorded (six or ten) and the label photographed
- [ ] Designation confirmed as Gateway 6 or Fiber Gateway 6, and the guide chosen accordingly
- [ ] ISP ticket recorded with the bridge answer in writing
- [ ] Baseline internet, TV and voice observed
- [ ] WAN lease, link rate and DNS verified after the change
- [ ] WAN address compared with the external public address
- [ ] Wired and wireless throughput tested against the subscribed tier
- [ ] Every Extender 6 and TV endpoint tested
- [ ] Inbound and outbound voice tested on ordinary numbers
- [ ] Persistence check: bridge still active after a coordinated reboot;
      **stop and roll back if it reverted**

---

## 10. Rollback procedures

1. Disconnect the replacement router's WAN cable.
   `[Unresolved]`
2. Ask Optimum to restore the original routing configuration on the account.
   `[Unresolved]`
3. Reconnect the original cabling as recorded in step 0, restore the original Wi-Fi
   settings, and re-pair any Extender 6 by repeating Optimum's pairing walkthrough
   `[Manufacturer-confirmed]` — the walkthrough is published; whether re-pairing is
   needed after a bridge rollback is `[Unresolved]`.
4. Retest internet, TV and voice against the baseline.
   `[Unresolved]`
5. Do not factory-reset the gateway; it is Optimum-owned equipment.
   `[Unresolved]`

---

## 11. Known limitations

- The guide cannot name the hardware, so it cannot state a DOCSIS revision, a port speed
  or a radio standard `[Unresolved]`
- Whether "Gateway 6" is a coax-only designation is not stated by Optimum in the material
  retrieved `[Unresolved]`
- Bridge availability, handoff port and TV/voice survival are all unknown
  `[Unresolved]`
- Extender 6 pairing is documented; whether it survives a bridge is not
  `[Unresolved]`

---

## 12. Unresolved questions

- **Q:** What is the manufacturer and model of the six-light Gateway 6?
  - Tried: Optimum extender page (light-count distinction only); community mentions of
    Ubee part numbers.
  - Open because: no Optimum document names one, and the community figures are unverified.
    `[Unresolved]`
- **Q:** Is the ten-light Fiber Gateway 6 the same hardware as the Fiber Gateway 6 Max?
  - Tried: both appear as separate entries in Optimum's material.
  - Open because: the picker distinguishes light counts, not models. `[Unresolved]`
- **Q:** Does either box offer bridge mode, and on which port?
  - Tried: nothing retrieved.
  - Open because: no document or field record. `[Unresolved]`
- **Q:** Do TV boxes and Extender 6 survive on a third-party router?
  - Tried: Optimum's pairing page implies a gateway dependency.
  - Open because: an implied dependency is not a tested result. `[Unresolved]`
- **Q:** Does voice survive a bridge?
  - Tried: nothing retrieved.
  - Open because: no document covers voice on this designation. `[Unresolved]`

---

## 13. Evidence classifications

| Classification | Count | Applies to |
|---|---|---|
| Manufacturer-confirmed | 13 | §1 (5), §2 (2), §3 (1), §4 (1), §5 (1), §6 (1), §8 (1), §10 (1) |
| Field-verified | 0 | None |
| Independently corroborated | 0 | None |
| Community-reported | 2 | §1 (1), §6 (1) |
| Unresolved | 50 | §1 (11), §2 (1), §3 (3), §4 (3), §5 (2), §6 (8), §7 (6), §8 (2), §10 (5), §11 (4), §12 (5) |

---

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Optimum "Extender 6 Install" page, gateway picker (Optimum Gateway 6 - with six lights; Optimum Fiber Gateway 6 - with ten lights) | CSC Holdings, LLC (Optimum) | Live page, retrieved 2026-12-06; no revision or date printed | The two designations and their light counts; that the pairing flow starts by selecting the gateway |
| 2 | Prior project draft, FG024 | This project | Revision 0.1, 2026-12-06 | Prior proposed workflow, open-item list, and the Optimum pages it named but did not open |

**Retrieval status.** Source 1 **was retrieved and inspected** on 2026-12-06 at
`https://www.optimum.net/pages/extender6.html` (HTTP 200). The two gateway entries and
their "with six lights" / "with ten lights" labels were read directly from the page
markup. The page is an interactive install wizard and carries **no printed revision or
date**, so it is dated here by retrieval only — a maintainer should re-check it before
relying on it. It contains no technical specification.

Source 2 names three Optimum pages: an Extender 6 install page (source 1 above), a
certified-modems page, and a fiber page. The certified-modems and fiber pages **were
fetched and inspected** on 2026-12-06 but render their content client-side from an
application shell; no gateway, port or speed statement could be read from either. They
therefore support nothing in this guide and are not cited as evidence. No Gateway 6
install-guide PDF exists at the Optimum user-guide path probed (HTTP 404 for four
plausible filenames), and no Gateway 6 data sheet was found.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: only the Optimum Extender 6 install page was retrieved; the gateway hardware itself is identified, not documented. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; Optimum Extender 6 page retrieved and inspected for the six-light / ten-light distinction; model identification left open. Not field-certified. | Preliminary |
