# Verizon Fios TW-210X-A ONT

**Equipment:** Verizon Fios TW-210X-A optical network terminal (ONT)
**Service:** Verizon Fios, 5 Gig internet-only
**Guide version:** 0.1.0
**Last updated:** 2026-12-11

## Summary

The TW-210X-A is a Verizon-supplied **ONT** — an optical-to-Ethernet media converter, not a
router. It has no routing, no Wi-Fi and no DHCP server of its own. Where Ethernet is
provisioned on it, the customer router terminates the WAN directly.

**This is among the simplest bypass cases the project has documented.** Because the ONT does not route, there
is no bridge-mode conversion to request, no double-NAT to escape, and no ISP router to
remove. The bypass is: ONT Ethernet to the customer router's WAN port, obtained by DHCP. That
is the whole procedure, and section 6 documents it from a firsthand installation.

**Field evidence is firsthand but incomplete.** One installation, performed by the reporter
and recorded from it. Hardware revision and ONT firmware were **not captured**, so the
field-verified bar in section 2 of [`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md)
is not met. Every numbered step is therefore published at community level.

---

## 1. Equipment identification

| Item | Detail | Classification |
|---|---|---|
| Supplier | Verizon (supplies the ONT) | `[Community-reported]` |
| Manufacturer | **Not established** — Verizon supplies the ONT, but nothing here establishes who builds it | `[Unresolved]` |
| Model | TW-210X-A | `[Community-reported]` |
| Device class | Optical network terminal (ONT); fibre to Ethernet | `[Community-reported]` |
| Routing / Wi-Fi / DHCP | None; the customer router provides all three | `[Community-reported]` |
| WAN handoff | RJ45 Ethernet | `[Community-reported]` |
| Speed tier observed | 5 Gig service | `[Community-reported]` |
| Hardware revision | **Unknown** — not recorded during installation | `[Unresolved]` |
| Firmware version | **Unknown** — ONT firmware is not exposed to the customer | `[Unresolved]` |
| Port count | Not established in this guide | `[Unresolved]` |

**Record before work.** Note the model from the ONT label and, where visible, any revision
suffix. Do not place serial numbers or MAC addresses in a field report.

---

## 2. Hardware revisions

**Unresolved.** No hardware revision has been recorded for the TW-210X-A.

Another TW-210X-A variant is not safe to assume equivalent. Record the label before relying
on any procedure here.

---

## 3. Firmware considerations

**Unresolved — and structurally so.** ONT firmware on a Fios installation is managed by
Verizon and is not exposed to the customer. It is not reachable through the ONT's own
interface, and the customer router cannot read it.

Whether any behaviour in this guide is firmware-dependent is therefore not answerable from
the customer side, and firmware dependence is **Unknown**. Nothing in this guide establishes
firmware independence: the one documented installation ran an unrecorded firmware, so treat the
procedure as **unverified against any specific version.** `[Unresolved]`

---

## 4. ISP service compatibility

| Item | Detail | Classification |
|---|---|---|
| ISP | Verizon Fios, Long Island, NY | `[Community-reported]` |
| Service type | 5 Gig, internet-only | `[Community-reported]` |
| Ethernet provisioned | Yes | `[Community-reported]` |
| Customer router required by ISP | No | `[Community-reported]` |
| Television | Not subscribed | `[Community-reported]` |
| Telephone | Not subscribed | `[Community-reported]` |

Because no Fios TV or voice service was present, none of the usual dependencies apply. The
TV and voice behaviour of this ONT is **not** documented here and should not be assumed from
other Fios guides.

---

## 5. Supported network topologies

### 5.1 ONT direct to customer router — the documented case

```
fibre --> TW-210X-A ONT --Ethernet--> customer router WAN --> LAN
```

The ONT converts optical to Ethernet. The customer router terminates the public address by
DHCP. There is no intermediate router and no bridge conversion.

`[Community-reported]` — one installation.

### 5.2 ONT with a Verizon router

Not documented here. Where a Verizon router is present, this guide does not apply; see the
individual Verizon router guides in this directory.

---

## 6. Installation and bypass procedure

### 6.1 What makes this case different

**There is no bridge-mode step.** The ONT is not a router, so there is nothing to put into
bridge mode and no ISP provisioning request to make. This is a **direct ONT-to-router
connection**, and it is the distinction that matters for anyone reading this guide alongside
the cable-gateway guides.

### 6.2 Procedure as performed

1. Confirm Ethernet is provisioned on the ONT. Where the previous ONT already had Ethernet
   active, no change is needed at this step.
2. Verizon performs the ONT replacement and service upgrade on site. **For a 5 Gig tier this
   is a Verizon-side hardware action, not something the customer performs.**
3. The Verizon technician provisions the replacement ONT **directly to the customer-owned
   router**. The customer router is present and connected at the time of provisioning.
4. **No Verizon router was required** for activation or testing. The evidence is direct: the
   technician provisioned the replacement ONT onto the customer router, and no Verizon router
   was present at any point.
5. The customer router obtains a **public IPv4 address by DHCP** on its WAN interface.
6. **No VLAN tagging, no MAC cloning, no bridge mode, no special WAN settings.** The WAN is
   plain DHCP.

### 6.3 Verification

Observed on the installation:

- Direct ONT-to-router Ethernet connection
- WAN port **5 (RJ45)** negotiated at **10 GbE**
- Integrated router speed test: **3,449 Mbps down / 6,396 Mbps up**
- Operational continuously since **March 2026**

**These figures are a single test and are not explained.** The upload measurement
(6,396 Mbps) **exceeds the nominal 5 Gig tier**, and also exceeds the download figure
(3,449 Mbps). Neither is accounted for here. A single speed test is a point measurement,
not a sustained one, and the test target may not reflect the line. **The cause is
unresolved and should not be inferred.** [Unresolved]

### 6.4 Repeatability

**Not repeated.** One installation, reported by the person who performed it.

---

## 7. WAN configuration requirements

| Requirement | Detail | Classification |
|---|---|---|
| Router WAN | DHCP | `[Community-reported]` |
| VLAN tagging | **None** | `[Community-reported]` |
| MAC cloning | **None** | `[Community-reported]` |
| Bridge mode | **Not applicable** — ONT does not route | `[Community-reported]` |
| PPPoE | Not used | `[Community-reported]` |
| Link speed observed | 10 GbE on the router WAN port | `[Community-reported]` |

Only a 10 GbE WAN port was observed working on this ONT. A slower WAN port is **untested** on
this ONT and may or may not negotiate; this guide does not promise compatibility at a lower link
speed. `[Unresolved]` The 10 GbE figure is what was observed, not a requirement.

---

## 8. Television and telephone dependencies

**Not applicable to this installation** — neither service was subscribed.

What happens to Fios TV or voice on a TW-210X-A is `[Unresolved]` and is deliberately not
inferred from other Fios equipment. Do not assume TV or voice behaves the same way here.

---

## 9. Installation verification

A successful installation shows:

1. Router WAN interface holds a public IPv4 address
2. Internet reachable without NAT traversal problems
3. WAN link up at the speed the port is capable of — 10 GbE on the port observed here
   (link speed, not throughput)

Items 1 through 3 were confirmed on the documented installation. **Throughput was not an
acceptance criterion**: the logged speed figures (section 6.3) exceeded the nominal tier and
remain unexplained, so they were inconsistent with the tier and are recorded as an open question,
not a check that passed.

---

## 10. Rollback procedures

`[Unresolved]` — no rollback has been performed or documented.

No ISP-side configuration change was needed to enable this deployment, but the customer-side
change is the router itself: a customer-owned router replaced the Verizon-supplied arrangement at
the ONT handoff. **Rollback was not tested.** The customer-side swap back is the only part of it
that follows from what this report observed; **whether ISP involvement is required is UNKNOWN**,
and no mechanism is asserted here. Do not assume rollback is a single customer-side action, and
do not assume it is anything more than that either: confirm it with Verizon before relying on it.
`[Unresolved]`

---

## 11. Known limitations

- **Hardware revision unknown.** Not recorded from the device label.
- **ONT firmware unknown**, and not obtainable by the customer.
- **Single installation.** No repeatability evidence.
- **Internet-only.** No TV or voice evidence; those behaviours are not documented here.
- **Port count not established.** Only the WAN handoff was observed.
- **Speed figures are one test at one time**, not a sustained measurement.

---

## 12. Unresolved questions

1. What hardware revisions of the TW-210X-A exist, and do they differ?
2. What ONT firmware was running during the documented installation?
3. Does the ONT expose any customer-reachable status interface?
4. How many Ethernet ports does the TW-210X-A have, and are they all active?
5. What happens to Fios TV and voice on this ONT model?
6. Does the procedure work where Ethernet was **not** previously provisioned?
7. Is a Verizon router ever required for activation on this model, or only for certain
   tiers?
8. Is the 10 GbE negotiation consistent across units, or dependent on the router's port?

---

## 13. Evidence classifications

| Classification | Count | Per-section breakdown |
|---|---|---|
| Manufacturer-confirmed | 0 | none |
| Field-verified | 0 | none |
| Independently corroborated | 0 | none |
| Community-reported | 19 | Section 1 (6), Section 4 (6), Section 5 (1), Section 7 (6) |
| Unresolved | 10 | Section 1 (4), Section 3 (1), Section 6 (1), Section 7 (1), Section 8 (1), Section 10 (2) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Firsthand installer report | Router Bypass Project field record | Installation March 2026; recorded 2026-12-11 | Direct ONT-to-router connection, DHCP WAN, 10 GbE negotiation, speed figures, absence of VLAN/MAC/bridge requirements |
| 2 | Verizon Fios equipment guides in this directory | Router Bypass Project | See individual guides | Surrounding Fios context only; **not** used to assert TW-210X-A behaviour |

**Retrieval status.** No manufacturer documentation for the TW-210X-A was retrieved. Device
class and interface behaviour rest on the firsthand installation record. Supporting
photographic and screenshot evidence exists but is not reproduced here, because it cannot be
published without disclosing identifiers.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-11 | Initial guide from a firsthand field installation. | Preliminary |
