# Customer-Owned DOCSIS 3.1 Modems (ARRIS SURFboard S33 / S34)

**Equipment:** ARRIS SURFboard S33 and S34 (standalone cable modems)
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

The S33 and S34 are standalone DOCSIS 3.1 cable modems. They contain no router, no
Wi-Fi and no voice ports, so on an Optimum coax internet-only account the bypass is
the simplest case: coax to the modem, one Ethernet cable to the replacement router's
WAN. No bridge conversion is involved.

**The manufacturer documents were all cited by the source but not opened for this
compilation.** Port layout, port speeds and link-aggregation behavior are therefore recorded as
community-level reports in section 1, not manufacturer-confirmed. Whether Optimum
accepts a specific S33 or S34 revision is account-specific and unresolved. The one
behavioral caution that matters most - do not swap in a bare modem if Optimum Phone
is subscribed - is also unresolved because the supporting policy page was not
retrieved.

**Not field-tested.** Every numbered step is unresolved.

---

## 1. Equipment identification

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | ARRIS | `[Community-reported]` |
| Models | SURFboard S33 and S34 | `[Community-reported]` |
| Device class | Standalone cable modem; no routing, no Wi-Fi, no voice | `[Community-reported]` |
| Coax | DOCSIS 3.1 RF input reported | `[Community-reported]` |
| Ethernet | One 2.5 GbE and one 1 GbE RJ45 port reported on both models | `[Community-reported]` |
| Routing / Wi-Fi / voice | None; the replacement router provides routing and Wi-Fi | `[Community-reported]` |
| Link aggregation | Not supported reported; a second port needs a second ISP-provisioned IP | `[Community-reported]` |
| S34 upstream split | Switchable low/mid-split filters reported; actual tier depends on the ISP | `[Community-reported]` |

**Record before work.** Exact model, hardware revision, and the cable MAC - privately,
never in a public field report.

**Identification caution.** S33 and S34 are different modems; do not treat a data
sheet for one as authoritative for the other. `[Unresolved]`

---

## 2. Hardware revisions

| Revision | Distinguishing features | Notes | Classification |
|---|---|---|---|
| Not enumerated | - | Read model and revision from the label before purchase | `[Unresolved]` |
| S33 vs S34 | Separate product models, not revisions of one device | S34 adds switchable upstream split filters reported | `[Community-reported]` |

---

## 3. Firmware considerations

- Firmware version: not stated `[Unresolved]`
- Whether the ISP pushes firmware or the unit ships fixed: not established `[Unresolved]`
- DOCSIS status page address for diagnostics: not verified `[Unresolved]`

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | Optimum reported to permit certified DOCSIS 3.1 equipment, but does not individually name S33/S34 | `[Unresolved]` |
| Television | Coax TV may be independent; IP boxes may require ISP equipment | `[Unresolved]` |
| Telephone | **Not supported** - these modems have no voice ports | `[Unresolved]` - requires the ISP policy page, not retrieved |

**Deployment decision.** Preferred for eligible coax internet-only accounts. Confirm
the exact model, service address and speed tier with Optimum before purchase; a modem
that is not accepted cannot be returned after use in many cases. `[Unresolved]`

---

## 5. Supported network topologies

**Topology A - Direct handoff (recommended)**

```
Optimum coax → S33/S34 → Ethernet (2.5 GbE) → [replacement router WAN] → LAN / APs
```

Only one Ethernet cable is used. A second port requires a second ISP-provisioned IP
address and is not a way to multiply throughput. `[Unresolved]`

---

## 6. Bridge mode and router bypass procedures

**Bridge mode does not apply.** A standalone modem has no routing function. If the
unit appears to route, it is not an S33/S34.

**Scope note.** The sequence is the underlying research's *proposed* activation and
handoff workflow; it has not been performed and is `[Unresolved]` throughout.

1. Confirm with Optimum that the exact modem and hardware revision will be
   provisioned. Have account details, serial number and cable MAC available privately.
   `[Unresolved]`
2. Preconfigure the replacement router's WAN for DHCP, default MTU, no VLAN tag or
   MAC cloning unless Optimum directs otherwise. Select a WAN interface capable of
   2.5 GbE if the tier needs it.
   `[Unresolved]`
3. After authorization, disconnect the old gateway. Move the coax to the new modem
   without changing the existing splitter topology. Connect the supplied power
   adapter and wait for registration.
   `[Unresolved]`
4. Connect the modem's 2.5 GE port directly to the replacement router's WAN using one
   Ethernet cable. Verify negotiated link speed and DHCP lease. If no lease appears,
   restart the modem, renew WAN DHCP after registration, and contact Optimum if
   unsuccessful.
   `[Unresolved]`
5. Check WAN address, DNS, wired speed and upload performance. A private or CGNAT
   address is not automatically evidence of double NAT; confirm the ISP addressing
   arrangement.
   `[Unresolved]`

**Warnings to preserve:**

> Do not replace a voice gateway with an S33 or S34 if Optimum Phone is subscribed.
> The modem has no voice ports. `[Unresolved]`

> Do not return the old gateway until every subscribed service passes. `[Unresolved]`

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP from the provider network | `[Unresolved]` |
| MTU | Default | `[Unresolved]` |
| WAN VLAN tagging | None unless Optimum directs | `[Unresolved]` |
| PPPoE | Not required | `[Unresolved]` |
| MAC cloning | Not required | `[Unresolved]` |
| WAN interface | 2.5 GbE where the subscribed tier needs it | `[Unresolved]` |

---

## 8. Television and telephone dependencies

- Legacy coax TV may be independent of the modem `[Unresolved]`
- IP-based TV boxes may require ISP equipment `[Unresolved]`
- No voice capability; Optimum Phone needs a separate voice-capable device `[Unresolved]`
- Confirm exact set-top models and dependencies before removal `[Unresolved]`

---

## 9. Installation verification

- [ ] Modem online and registered; record DOCSIS status and firmware if accessible
- [ ] WAN lease, addressing classification and Ethernet link speed verified
- [ ] Wired download/upload and DNS tested against the subscribed service
- [ ] Wi-Fi and client connectivity verified; reboot recovery tested
- [ ] All subscribed TV features tested: live channels, guide, VOD, DVR and apps
- [ ] Telephone service verified through separate approved equipment, if retained
- [ ] Persistence check: modem and router recover after a power cycle

---

## 10. Rollback procedures

1. Disconnect the replacement modem.
   `[Unresolved]`
2. Restore original coax, Ethernet and power connections.
   `[Unresolved]`
3. Ask Optimum to reactivate the original modem or gateway if provisioning changed.
   `[Unresolved]`
4. Restore original WAN settings on the replacement router if necessary, then verify
   all services.
   `[Unresolved]`

Avoid factory resets unless support explicitly requires them. `[Unresolved]`

---

## 11. Known limitations

- No routing, Wi-Fi or voice `[Community-reported]`
- Single-client default; no link aggregation `[Community-reported]`
- Second Ethernet port requires a second ISP-provisioned IP `[Community-reported]`
- Per-model Optimum acceptance is not established `[Unresolved]`
- S34 upstream split is filter-dependent and the actual tier is ISP-dependent
  `[Community-reported]`

---

## 12. Unresolved questions

- **Q:** Does Optimum accept this exact model and revision on this account?
  - Open because: Optimum's published criteria were not retrieved. `[Unresolved]`
- **Q:** What is the local upstream split, and does the S34 filter help here?
  - Open because: depends on plant configuration. `[Unresolved]`
- **Q:** Do IP-based TV boxes depend on the old gateway?
  - Open because: not enumerated. `[Unresolved]`
- **Q:** What firmware and DOCSIS status page does the unit expose?
  - Open because: not documented. `[Unresolved]`
- **Q:** Field validation and photographs.
  - Open because: none recorded. `[Unresolved]`

---

## 13. Evidence classifications

| Classification | Count | Per-section breakdown |
|---|---|---|
| Manufacturer-confirmed | 0 | none |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 13 | Section 1 (8), Section 2 (1), Section 11 (4) |
| Unresolved | 39 | Section 1 (1), Section 2 (1), Section 3 (3), Section 4 (4), Section 5 (1), Section 6 (8), Section 7 (6), Section 8 (4), Section 10 (5), Section 11 (1), Section 12 (5) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Optimum certified modems (page) | Optimum | **Not retrieved, not dated, not quoted** | Reported DOCSIS 3.1 eligibility criteria and activation contact |
| 2 | ARRIS S33 / S34 Ethernet port documentation | ARRIS | **Not retrieved, not dated, not quoted** | Reported port layout and speeds |
| 3 | ARRIS link-aggregation support documentation | ARRIS | **Not retrieved, not dated, not quoted** | Reported lack of link aggregation |
| 4 | ARRIS S34 data sheet (Cox-hosted copy) | ARRIS | **Not retrieved, not dated, not quoted** | Reported upstream split filters |

**Retrieval status.** None of the four sources was opened for this compilation. All
are named, none dated, none quoted. Every community-level claim in section 1 is a credible
secondary report about an ARRIS product, not a verified manufacturer statement, and
no claim here is manufacturer-confirmed. Source 1 is a policy page; the DOCSIS 3.1
eligibility and the no-voice rule rest on it and are unresolved. Source 4 is hosted by
another ISP (Cox) and supports only the reported S34 filter behavior. No URL is
reproduced because none was re-verified.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: none of them was opened, so every port and speed figure is a community-level report. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
