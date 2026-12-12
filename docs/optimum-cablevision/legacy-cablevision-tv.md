# Legacy Cablevision Television Equipment

**Equipment:** Retired Optimum / Cablevision set-top families, including a Samsung HD
cable set-top family and a Scientific Atlanta / SA8300 family
**Service:** Optimum (formerly Cablevision)
**Guide version:** 0.1.0
**Last updated:** 2026-12-06

## Summary

This guide covers the coax-fed set-top equipment that Cablevision and then Optimum
deployed before the Altice One generation: a Samsung HD set-top family, a
Scientific Atlanta family that includes a unit identified as the SA8300, and the
HD / SD outputs those units carry. The source material describes them by role and
by output type only. It gives no port list, no MoCA generation, no model-by-model
behavior, and no activation or retirement rule beyond a return-policy statement.

The professional position is therefore narrow and honest: **this guide contains no
bypass procedure and cannot supply one.** The correct action for a router-only
change is to leave the coax distribution, the splitters, the smart cards and the
set-tops exactly as they are, replace only the routing device, and test every
subscribed television feature against the baseline. Whether interactive services
survive is an open question that no document obtained here answers.

The strongest claim in this guide is the source's own description of a coax feed
reaching the set-top box without a customer router in the path. Everything else
about these units — models, outputs, return exemption, retirement timing — is
community-level at best, and most of the technical detail is unresolved. Retired
equipment with no retrievable documents is legitimately almost entirely
unresolved, and this guide is written that way rather than manufacturing
confidence to look researched.

This summary carries no markers; each point is marked again where it is made.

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

| Model / family | Role as the source states it | Technical detail available | Classification |
|---|---|---|---|
| Samsung HD cable set-top | Coax-fed HD set-top; exact model to be read from the label | Role only | [Community-reported] |
| Scientific Atlanta (SA8300 identified) | Legacy set-top family; local DVR may be present | Role only | [Community-reported] |
| HD / SD outputs | An Optimum installation guide documents HDMI and legacy RF output configurations | Output types only | [Community-reported] |
| Ethernet / MoCA ports on set-tops | No universal LAN or MoCA requirement established | None | [Unresolved] |

**No manufacturer document was retrieved for any unit in this family.** Every row
above is a role statement from the underlying research, not a datasheet. No port
count, link rate, MoCA version, or DVR capacity is recorded here, because
inventing a plausible specification is the failure this guide exists to avoid.
[Unresolved]

**Identification caution.** The source names families, not unique models. A Samsung
HD box and an SA8300 box are different hardware and must not be treated as
interchangeable when reading this guide or ordering a replacement. Record the
label, the suffix and the serial number of every unit on site.
[Community-reported] — that they are distinct hardware is plain from the names;
no document enumerates the differences.

**Boundary condition.** Altice One, the Altice One Mini and the fiber television
endpoints are a different generation and are covered by their own guides. Whether
any of them depends on the router in the same way this family does is
[Unresolved].

---

## 2. Hardware revisions

The source does not enumerate hardware revisions for any unit in this family, and
no manufacturer document was obtained.

| Item | Status | Classification |
|---|---|---|
| Revision list per unit | Not documented | [Unresolved] |
| Revision-dependent behavior | Not documented | [Unresolved] |
| How to read a revision from the label | Not documented | [Unresolved] |

Record whatever the label prints during any inventory. [Unresolved] — no
revision-specific behavior is known, so the record is for the next investigator,
not for a decision today.

---

## 3. Firmware considerations

- Firmware versions for any unit in this family: not stated
  [Unresolved]
- Whether firmware is pushed by the cable system operator and whether a unit can
  be updated by the customer: not documented [Unresolved]
- Whether any menu or configuration behavior differs between firmware releases
  [Unresolved]
- Whether an unused Ethernet port on a set-top is administratively enabled
  [Unresolved]

The source states that unused ports must not be assumed active. That is a
warning, not a capability statement: it says nothing about whether the port
exists or what it does. [Unresolved]

---

## 4. ISP service compatibility

| Service | Compatibility | Classification |
|---|---|---|
| Internet | Not provided by this family; set-tops are not modems or routers | [Unresolved] |
| Television | Coax-fed; operated only on Cablevision / Optimum coax service | [Community-reported] |
| Interactive services (guide, on-demand, apps, remote DVR) | Whether they depend on the ISP router or gateway | [Unresolved] |
| Telephone | Not provided by this family | [Unresolved] |

**Deployment decision the source does support.** The source's preferred candidate
is to retain the existing coax distribution and set-tops while replacing only the
separate internet router or bridging the internet gateway, because the ISP
installation guide shows a direct coax feed to the set-top box with no customer
router in that connection path [Community-reported] — the installation guide was
named but not opened, so this is not a manufacturer statement here.
That arrangement does not prove every interactive service survives a bypass.
[Unresolved]

**Return guidance.** Scientific Atlanta equipment is exempt from return under the
return guidance the source cites [Community-reported] — the return policy was
named but not opened. That exemption does not establish a retirement date, nor
whether an existing box can still be activated on a new or changed account.
Confirm service at the specific address before changing equipment. [Unresolved]

---

## 5. Supported network topologies

The source describes one arrangement and it is the status quo, not a new design.

**Topology A — Retain the coax television path (the only topology the source supports)**

```
Optimum coax feed → existing splitter → each authorized cable set-top
                                     → HDMI, or the existing AV distribution
```

This is the source's television path and it does not include a customer router.
[Community-reported] — the installation-guide description was named, not opened.

**Topology B — Internet path alongside it**

```
Existing splitter → stand-alone modem, or ISP-bridged gateway
                  → Ethernet → [replacement router WAN] → LAN / APs
```

Internet is separate from the set-top path in this description. [Community-reported]

**Topology C — Any arrangement that moves set-tops onto the replacement router's
LAN**

Not described. The source offers no procedure for putting a cable set-top on a
customer LAN, and warns against adding a MoCA adapter without a documented
requirement. [Unresolved]

---

## 6. Bridge mode and router bypass procedures

**This guide contains no bridge procedure for these set-tops, by design.** Set-tops
are not routers and no document obtained here describes bridging one. The only
network change the source supports alongside them is the router-only change in
§5, and that has not been performed and recorded for this equipment family.
[Unresolved]

### 6.1 Router-only change with the television path retained

**Prerequisites.** A full inventory; an Optimum ticket number; customer agreement
to a possible interruption; the original configuration written down.

**Scope note.** The sequence below is the underlying research's *proposed* workflow. It
has not been performed and is [Unresolved] throughout. It is deliberately short
because the source's own position is that the television path should be left
alone.

1. Inventory every set-top: room, label model and serial, coax path and splitter,
   HDMI or analog output, remote-control method, and any DVR subscription. Also
   record the existing gateway or modem model, its bridge state, telephone
   service, and app use. Test every subscribed feature before work.
   `[Unresolved]` — inventory only; no document states what the operator asks
   for.
2. Preserve coax splitters, filters and wiring exactly as found. Do not add a
   MoCA adapter unless a documented requirement exists for it.
   `[Unresolved]`
3. If the internet access device is a separate modem, replace only the Ethernet
   router. If it is an integrated gateway, request Optimum-supported bridge mode
   and confirm the designated Ethernet port. Do not exchange or deauthorize a
   working set-top as part of a router-only change.
   `[Unresolved]` — the integrated-gateway bridge is covered, unverified, in the
   gateway guides; it is not established for any model here.
4. Configure the replacement router's WAN for DHCP, default MTU and no VLAN tag
   unless Optimum states otherwise. Verify the WAN lease, link speed and internet
   service.
   `[Unresolved]`
5. Test every set-top before changing any other network setting. If a box must be
   rebooted, follow Optimum's guidance and preserve the smart card and its
   existing provisioning.
   `[Unresolved]` — no reboot procedure was obtained.
6. Verify the AV control system, HDMI switching, audio and channel commands.
   Do not change a set-top's output settings unless a specific failure is being
   chased.
   `[Unresolved]`
7. Confirm with Optimum that the existing boxes can remain active on the account
   before declaring success.
   `[Unresolved]` — account-level eligibility is not documented.

**Destructive-step safeguards.** Step 3 changes either the routing profile or the
physical router; on an integrated gateway it is an Optimum action. Step 5 touches
a working set-top and may lose its provisioning. Step 2 forbids the change most
likely to be attempted in error, a MoCA adapter added "because the topology
drawing has one."

**Step 0 — before anything.** Write down the full inventory from step 1, obtain
the customer's agreement to a possible interruption on internet, television and
voice, and confirm Optimum will restore the original routing profile.

**ROLLBACK.** Reconnect the original router, or ask Optimum to restore the
original gateway mode. Restore any coax or Ethernet connection that was changed.
Confirm WAN and every television and voice service against the baseline. Escalate
persistent authorization, RF or interactive-service failures to Optimum.
Do not factory-reset a set-top and do not remove a smart card.

**STOP CONDITION.** Stop and roll back if any set-top loses live service after
step 3 and the box is not on a documented alternative path, or if any interactive
service fails and Optimum cannot confirm the box should still be active on the
account.

**Preserve these warnings from the source, in substance:**

> Do not exchange or deauthorize a working set-top as part of a router-only change.
> (Source warning, preserved.)

> Do not add a MoCA adapter unless a documented requirement exists. (Source
> warning, preserved.)

> Do not factory-reset set-tops or remove smart cards. (Source warning, preserved.)

---

## 7. WAN configuration requirements

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | DHCP | [Unresolved] |
| MTU | Default | [Unresolved] |
| WAN VLAN tagging | None unless Optimum states otherwise | [Unresolved] |
| PPPoE | Not required | [Unresolved] |
| MAC cloning | Not required | [Unresolved] |
| IPv6 | Not stated | [Unresolved] |

These describe the replacement router for the internet path in §5. They say
nothing about the set-tops, which do not configure a WAN. Use the guide for the
replacement router actually deployed. [Unresolved]

---

## 8. Television and telephone dependencies

### 8.1 Set-top service dependency

- The set-tops are coax-fed, and the source's topology routes the coax feed direct
  to the box rather than through a customer router [Community-reported]
- Interactive services — guide, on-demand, apps, remote DVR — may require a path
  the source does not trace [Unresolved]
- Whether an unused Ethernet port on a set-top is active [Unresolved]
- Whether local DVR storage in an SA8300-family unit continues to record after a
  network change [Unresolved]

### 8.2 AV and control integration

- HDMI or legacy RF output must be confirmed per room against the existing
  distribution [Unresolved]
- Whether an AV control system's channel and input commands depend on IR, IP, or
  the HDMI path [Unresolved]

### 8.3 Telephone

- Voice is provided by the modem or gateway, not by these set-tops
  [Unresolved]
- Retain the provisioned voice device and its wiring; alarm-system or
  medical-alert dependencies should be confirmed with the customer before any
  change [Unresolved]

---

## 9. Installation verification

Applies to the router-only change, never to the set-tops, which should be
unchanged.

**Checklist status.** Every row is [Unresolved]: no field report exists for this
equipment, so no item has been observed to pass.

- [ ] Every set-top inventoried: label model, serial, coax path, output type, remote method, DVR role
- [ ] Baseline recorded: live channels, guide, on-demand, DVR, apps
- [ ] Optimum ticket recorded and existing boxes confirmed activatable on the account
- [ ] Replacement router WAN lease and negotiated link speed recorded
- [ ] DNS and internet access tested from a wired and a wireless client
- [ ] Live channels and subscribed premium channels tested on **every** set-top
- [ ] Guide, on-demand playback, pause and restart tested where subscribed
- [ ] Local DVR recording and playback, and multiroom or cloud DVR, tested where subscribed
- [ ] Optimum app, in-home streaming and remote DVR tested where used
- [ ] Inbound and outbound calls tested where voice is subscribed
- [ ] AV control, HDMI switching and audio verified in every room
- [ ] Gateway restart recovery verified; **stop and roll back if any set-top
      does not recover its live service**

---

## 10. Rollback procedures

1. Reconnect the original router, or ask Optimum to restore the original gateway
   mode.
   [Unresolved]
2. Restore any coax or Ethernet connection that was changed.
   [Unresolved]
3. Re-run the baseline from the checklists in section 9.
   [Unresolved]
4. Escalate any persistent authorization, RF or interactive-service failure to
   Optimum.
   [Unresolved]
5. Do not factory-reset a set-top and do not remove a smart card during
   recovery; the source warns against both and no recovery outcome is documented.
   [Unresolved]

---

## 11. Known limitations

- No per-model port, link, or MoCA data exists for any unit in this family; a
  technician holding one of these boxes cannot identify its capabilities from
  this guide. [Unresolved]
- Whether any interactive service depends on the ISP router is unknown, so
  television survival cannot be promised for any topology change.
  [Unresolved]
- The return exemption for Scientific Atlanta equipment does not establish a
  retirement date or current activation eligibility.
  [Community-reported] — the policy was named, not opened.
- Nothing in this guide has been field-tested. [Unresolved]

---

## 12. Unresolved questions

- **Q:** What exact Samsung and Scientific Atlanta models are still in service, and
  what interfaces does each have?
  - Tried: the source gives families and one SA8300 identification; no
    datasheet or manual was obtained.
  - Open because: no inspection. [Unresolved]
- **Q:** Do any interactive television services depend on the Optimum router or
  gateway's presence?
  - Tried: the source describes a direct coax feed and does not trace the
    interactive path.
  - Open because: not documented. [Unresolved]
- **Q:** Is there a retirement date for this equipment, and can an existing box
  still be activated on a changed account?
  - Tried: the source cites a return-policy exemption only.
  - Open because: the policy was not opened and is account-specific.
    [Unresolved]
- **Q:** Is an unused Ethernet port on any set-top active?
  - Open because: not documented. [Unresolved]
- **Q:** Does local DVR recording in an SA8300-family unit survive a network
  change?
  - Open because: not documented and not observed. [Unresolved]
- **Q:** Field validation and photographs of any unit.
  - Open because: none recorded. [Unresolved]

---

## 13. Evidence classifications

| Classification | Count | Applies to |
|---|---|---|
| Manufacturer-confirmed | 0 | None |
| Field-verified | 0 | None |
| Independently corroborated | 0 | None |
| Community-reported | 11 | §1 (4), §4 (3), §5 (2), §8 (1), §11 (1) |
| Unresolved | 56 | §1 (3), §2 (4), §3 (5), §4 (5), §5 (1), §6 (9), §7 (7), §8 (7), §9 (1), §10 (5), §11 (3), §12 (6) |

## 14. Source citations

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | Optimum Samsung / Scientific Atlanta self-install guide | Optimum | Not recorded; **not retrieved** | Coax feed to the set-top, HDMI and legacy RF outputs |
| 2 | Optimum equipment lineup guidance | Optimum | Not recorded; **not retrieved** | SA8300 identification |
| 3 | Equipment return policy | Optimum | Not recorded; **not retrieved** | Scientific Atlanta return exemption |
| 4 | Service troubleshooting guidance | Optimum | Not recorded; **not retrieved** | Set-top reboot guidance (referenced, not reproduced) |
| 5 | Optimum app requirements | Optimum | Not recorded; **not retrieved** | App and in-home streaming dependency (referenced only) |

**Retrieval status.** None of the five sources was opened. Each is named in the
underlying research with a description of what it says, and none carries a
revision, a date or a quoted passage in the material available for this
compilation. Attempts to reach Optimum's public support material during this
revision found no customer-facing page for these retired units that could be
cited. Consequently **this guide contains no [Manufacturer-confirmed] claim**:
nothing in it rests on a document that was opened. The one source statement
that shapes the deployment decision — a direct coax feed to the set-top — is a
description of a document that was not read, and is recorded as
[Community-reported] with that limitation stated where it appears.

**Derivation statement.** This guide is a technical reference compiled from the sources
listed in section 14; no installation described here was performed under the
field-verification standard. Source count and retrieval state per section 14: none of them was opened, so this guide carries no Manufacturer-confirmed claim. None of the documents named above was inspected for the purpose of this 0.2.2 revision;
the states recorded are those of the 0.1 conversion and section 14 is unchanged.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | 2026-12-06 | Initial consolidation of source material; not field-certified. | Preliminary |
