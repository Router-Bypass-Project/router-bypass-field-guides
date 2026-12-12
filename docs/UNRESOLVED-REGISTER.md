# Unresolved Research Register

Every guide in this repository carries open questions. This file consolidates them so the
project can be worked on deliberately rather than guide by guide.

**This register is deliberately uncomfortable reading.** It is the honest state of what is
not known. A high count here is not a failure — a low count with no field reports would be.

See [`VERIFICATION-STANDARDS.md`](../VERIFICATION-STANDARDS.md) §5 for what Unresolved means.

---

## Status summary

Regenerated from the guides after the final consolidation pass: the classification model was reduced
to five and the qualified form withdrawn. All 27 numbered guides carry a row here: FG001-FG025
were converted across batches 1-5, and FG026-FG027 were published from firsthand field reports.
Do not hand-edit: run `tools/rewrite_register.py`. Each figure is the count of markers actually present in that
guide body; each guide section 13 is generated from them. The five classification counts AND the
field-report count are validated: the five classifications against the guide body, the
field-report count against the `Related guide` links in `field-reports/`. A row that disagrees, a missing row, an orphaned row for an FG with no guide, a
row whose label does not resolve to exactly one guide, a second row for the same guide under a
different label, a row with a non-numeric count cell, a missing column, or a missing field-report
column all fail the evidence validators.

Two numbers are deliberately kept apart. **Total field reports** is the number of reports in
`field-reports/`; **distinct guides covered** is the number of different guides those reports
document. A guide with two reports counts once as a covered guide. Every count of "guides with a
documented installation" on this page and in the README is the distinct-guide figure.

| Guide | Manufacturer-confirmed | Field-verified | Independently corroborated | Community-reported | Unresolved | Field reports |
|---|---|---|---|---|---|---|
| CR1000A | 9 | 0 | 0 | 19 | 46 | 0 |
| CR1000B | 9 | 0 | 0 | 15 | 64 | 0 |
| G3100 | 10 | 0 | 0 | 16 | 63 | 0 |
| G1100 | 6 | 0 | 0 | 12 | 61 | 0 |
| MI424WR | 9 | 0 | 0 | 15 | 70 | 0 |
| Westell 9100EM | 9 | 0 | 0 | 11 | 63 | 0 |
| Legacy TV (FG007) | 3 | 0 | 0 | 23 | 46 | 0 |
| Quantum TV VMS1100/IPC1100 (FG008) | 14 | 0 | 0 | 9 | 73 | 0 |
| Fios TV One VMS4100/IPC4100 (FG009) | 0 | 0 | 0 | 14 | 74 | 0 |
| Fios TV+ VMS4100ATV/Stream (FG010) | 8 | 0 | 0 | 3 | 80 | 0 |
| TM1602G | 12 | 0 | 0 | 5 | 40 | 0 |
| TM3402 (FG012) | 0 | 0 | 0 | 2 | 63 | 0 |
| F@st 5260CV (FG013) | 0 | 0 | 0 | 16 | 45 | 0 |
| TG1672G (FG014) | 0 | 0 | 0 | 15 | 46 | 0 |
| UBC1319 (FG015) | 0 | 0 | 0 | 13 | 45 | 0 |
| UBC1322 (FG016) | 0 | 0 | 0 | 15 | 46 | 0 |
| UBC1326 (FG017) | 0 | 0 | 0 | 12 | 45 | 0 |
| Customer-owned DOCSIS 3.1 (FG018) | 0 | 0 | 0 | 13 | 39 | 0 |
| Legacy Cablevision TV (FG019) | 0 | 0 | 0 | 11 | 56 | 0 |
| Altice One | 2 | 0 | 0 | 7 | 47 | 0 |
| Fiber Gateway GR140DG (FG021) | 27 | 0 | 0 | 2 | 59 | 0 |
| Fiber Gateway GR240BG (FG022) | 21 | 0 | 0 | 3 | 66 | 0 |
| Gateway 5 (FG023) | 24 | 0 | 0 | 2 | 50 | 0 |
| Gateway 6 (FG024) | 13 | 0 | 0 | 2 | 50 | 0 |
| Fiber Gateway 6 Max (FG025) | 0 | 0 | 0 | 21 | 46 | 0 |
| UBC1338 (FG026) | 0 | 0 | 0 | 20 | 11 | 1 |
| TW-210X-A ONT (FG027) | 0 | 0 | 0 | 19 | 10 | 1 |

**Field reports received: two.** `FR-001` records Optimum enabling bridge mode
remotely on a Ubee UBC1338; `FR-002` records a Verizon Fios TW-210X-A ONT connected
directly to a customer router. Both are published as `[Community-reported]`, not
Field-verified, because hardware revision and firmware were not recorded in either
case. Every other procedure here remains untested against a real installation, and
that is still the single most important fact on this page.

There are five classifications and no others: Manufacturer-confirmed, Field-verified,
Independently corroborated, Community-reported, Unresolved. Retrieval status is not a
classification; it is stated in prose in each guide's section 14.
`Manufacturer-confirmed` requires an official document that was identified and actually
opened. Where the only documents are identified but not opened, the claims are
Community-reported or Unresolved. FG009 (VMS4100/IPC4100) carries zero
Manufacturer-confirmed claims because no manual for that product could be obtained: the
IPC4100 download returned an HTML error page rather than a document. FG010 (Fios TV+)
carries eight, quoted from the Fios TV+ setup instructions (Verizon, form 01-24).


The `Unresolved` counts rose across the board because behavior, procedure, policy and
firmware claims that rested on named-but-unopened documents were downgraded. Those are the
claims a technician would otherwise follow as a procedure.

---

## The cross-cutting unknowns

These recur across guides. Resolving one resolves many.

### U1 — True WAN bridge mode

No Verizon or Optimum router has been confirmed to support a genuine WAN bridge that
passes the public address to a third-party router. Several guides describe reported
behavior. **None is verified.** This is the central question of the whole project and it
remains open for every ISP-supplied router.

### U2 — DHCP persistence after reboot

Several guides describe disabling an ISP router's DHCP server so a replacement can serve
the LAN. Whether that setting survives a reboot, a power loss, or a firmware update is
**unverified on every device**. A technician can be locked out if it reverts.

### U3 — Firmware version dependence

Almost no guide records firmware versions. Behavior differences between firmware
releases are therefore unattributed — a report of "it works" or "it doesn't" may be a
firmware difference rather than a hardware or method difference.

### U4 — Hardware revision dependence

Models reuse names across internal revisions. MI424WR is the clearest case, but G3100,
G1100, CR1000B and the Altice One family all carry revision uncertainty. No guide has a
reliable label-based revision identification procedure.

### U5 — Television dependencies

Every guide documents uncertainty about what happens to TV service when routing changes.
Fios TV One/TV+, Optimum Minis, and legacy set-tops each have untested interactions with
a third-party router. No guide can promise TV survives a given topology.

### U6 — Telco/voice dependencies

Similar to U5 for voice service. ONT-side voice is better understood; gateway-side voice
is not.

### U7 — Acceptance criteria validation

Every guide has an acceptance checklist. **Not one has been run against a real install.**
The checklists are reasoned, not field-proven.

### U8 — Television endpoints on a non-ISP LAN

The four television guides (FG007–FG010) sharpen U5 into a specific question: when the
television endpoints live on the IP LAN, do they still reach their media server, and do the
interactive services still work? Three distinct mechanisms are involved — coax RF from the
ONT to the server, MoCA between server and clients, and IP for interactive services — and
**no guide establishes that all three survive a topology change.** Do not read any
television guide in this repository as a promise that TV keeps working.

### U9 — Whether any Verizon router can serve as a LAN-to-MoCA bridge in a TV deployment

FG008, FG009, and FG010 each propose retaining the Verizon router as a LAN-to-MoCA bridge,
and FG010 documents the procedure only for a G1100. **Whether a CR1000A or CR1000B can take
that role in a TV+ deployment is explicitly unverified**, and whether the G1100, G3100, or
CR-series differ in the bridge settings they expose is stated but not enumerated. This is
the single most useful test to run for any TV site.

### U10 — Retired-equipment migration timing

FG007 documents Verizon's retirement of the Motorola and Cisco set-top families, with
approximate dates. **What happens to an account that has not migrated, and whether any of
this equipment still delivers service, is not established** and is account-specific.

### U11 — Unverified product designations (Fios TV+)

FG010 records the media server and endpoint designations as the source gives them —
"VMS4100ATV", "Stream TV", "Stream TV MoCA adapter" — and the source itself flags the
designations as needing verification. **No designation is confirmed.** A technician should
record the label on the unit and not rely on the guide's naming.

### U12 — Optimum bridge provisioning on integrated cable gateways (FG014–FG017)

Four Optimum integrated gateways in this repository (TG1672G, UBC1319, UBC1322, UBC1326)
are documented as bypassable **only** through ISP-provisioned bridge mode, because none of
the underlying research establishes a local bridge menu on the Optimum build. **One guide now records
such an instance** - `ubc1338.md`, on the UBC1338, from a firsthand installer account.
That does not extend to TG1672G, UBC1319, UBC1322 or UBC1326, and the handoff port was not
recorded even for the UBC1338. For those four models no confirmed instance exists, and none
identifies which Ethernet port becomes the handoff. This is the Optimum equivalent
of U1 and the most useful question to settle for cable accounts: if Optimum will
provision bridge mode on one of these models, several guides collapse into one
procedure. Until then, treating any of them as bridgeable is a guess.

### U13 — Retrieved Optimum documentation

FG012–FG018 name an Optimum certified-modem policy page and several manufacturer data
sheets, quick-install guides and FCC filings. **None was retrieved, dated or quoted for
this compilation.** That is why none of the seven guides contains a Manufacturer-confirmed
claim. One retrieved, archived copy of the Optimum policy page would change the
eligibility rows across all seven guides at once and is the highest-value document to
obtain. It still would not settle U14: the fiber gateways do not appear on a
cable-modem policy page.

### U14 — Optimum fiber gateway bridge provisioning (FG021, FG022)

Both fiber gateways are integrated GPON ONTs: the optical path cannot be moved to
third-party equipment, so a bypass is an Optimum-provisioned bridged handoff or a
gateway replacement. **Neither supplier manual obtained for these gateways describes a bridge
mode.** The GR140DG manual's WebGUI chapter lists no bridge item; the GR240BG manual has
no WebGUI or user-configuration chapter; its Configuration chapter covers OLT
activation and software download only. That does not prove Optimum cannot provision one — the
manuals describe the generic product, not the ISP build — but it does mean no guide can
say which port, whether Wi-Fi and voice survive, or whether the setting persists. Community
claims name LAN 1 on the GR140 series; independent material names LAN 4 and a faster port
on the GR240 family, which the GR240BG manual contradicts. **Two field questions settle
this section:** an Optimum ticket confirming a bridged handoff on either model, and the
port it lands on.

### U15 — Optimum legacy television document trail (FG019)

No Optimum document covering the retired Samsung and Scientific Atlanta set-top families
could be obtained. The guide therefore has no Manufacturer-confirmed claim, no per-model
interface data, and no retirement date; its only deployment guidance is the source's
statement that the coax path to the set-tops should be left alone. **What would change it:**
a retrieved Optimum self-install guide or a return-policy page naming these units, both of
which would lift the role rows and the return-exemption statement out of
Community-reported.

### U16 — Optimum marketing designations versus hardware models (FG023–FG025)

Optimum sells customer equipment by **marketing generation**: "Gateway 5", "Gateway 6",
"Fiber Gateway 6", "Fiber Gateway 6 Max". These are not model numbers, are not printed on
the label, and are not interchangeable between accounts or years. A technician told to
"bridge the Gateway 5" does not know from that name which box is in the room.

The gap is not academic. For FG023 the one retrieved Optimum document ties the name to a
single label example (Ubee UBC1322BA00), so the guide can name hardware for that unit and
nothing else. For FG024 the only manufacturer statement retrieved distinguishes two boxes
by **counting front-panel lights** (six versus ten), which identifies a class, not a part.
For FG025 no Optimum document names the hardware at all. **No guide in this batch can say
"a Gateway 6 is a <model>" with any confidence**, and none does.

Resolving this needs one of two things: an Optimum procurement or support document that
maps designation to model for current accounts, or a set of label photographs from the
field that a maintainer can collate. Until then, every guide in this family starts and
ends with "read the label".

It is also the reason these three guides are short on technical facts. The vendor data
sheets that would exist for the underlying models were not located, and inventing a model
number to make a guide look complete was explicitly refused.

---

## Per-guide open questions

### CR1000A
WAN bridge availability; TV compatibility behind a third-party router; DHCP persistence;
standalone MoCA adapter compatibility; firmware-specific menu paths; the CR1000A-specific
TV workaround; revision behavior; whether "keep the original router for activation" has a
defined activation step.

### CR1000B
Nine Manufacturer-confirmed interface rows are quoted from the inspected CR1000B user
guide (Verizon, (c) 2022). Router behavior and the lease-release path remain
Community-reported or Unresolved; open question is whether CR1000A guidance transfers.

### G3100
Hardware revisions not enumerated; DHCP Release control is firmware-dependent; E3200
extender behavior after demotion is unspecified; coax-WAN-to-Ethernet migration path needs
Verizon provisioning.

### G1100
Hardware revisions unstated; MoCA 2.0 attributed only to a community reference; wireless
standard given only as "legacy"; WAN-side IPv6 not addressed.

### MI424WR
No complete revision list; no revision-to-MoCA-generation mapping; Rev G port rates and
MoCA generation unknown; no label-based revision identification table — and the source
forbids inferring revision from enclosure color without providing a substitute.

### Westell 9100EM
WAN port rated speed; MoCA version; revision differences; how the 9100VM differs; whether
the legacy administrative paths still function on deployed units.

### TM1602G
Twelve Manufacturer-confirmed interface rows are quoted from the ARRIS TM1602 datasheet.
The Optimum customer-owned modem policy remains Unresolved pending an identifiable source;
existing-unit grandfathering; firmware; which set-top models depend on ISP routing;
RF diagnostic thresholds; battery restart behavior; whether MAC cloning is required.

### Altice One
Bridge availability; model-specific port speeds; TV behavior after bridge; hardware
variants; whether Optimum offers separated gateway and TV equipment; rollback dependence
on ISP action.

### TM3402 (FG012)
Whether this is the currently certified Optimum two-line voice modem; which Ethernet
port Optimum enables and whether more than one is active; link-aggregation support;
firmware in scope; RF diagnostic address and thresholds; which TV set-tops depend on ISP
routing; whether the proposed cutover works on an Optimum account.

### F@st 5260CV (FG013)
Whether the Optimum build exposes any bridge mode; true port speeds, radio standard and
revision series (currently an independent hardware reference that was not retrieved); how
the CV build differs from the generic F@st 5260; which Optimum TV endpoints depend on the
router.

### TG1672G (FG014)
Whether Optimum firmware exposes NAT Mode / Bridged; which port becomes active; whether
Wi-Fi and MoCA remain active when bridged; whether the gateway is still manageable after
bridging; bridge persistence across reboot and firmware update; account eligibility.

### UBC1319 (FG015)
Whether bridge mode is supported at all; the designated bridge port; voice-port count
and MoCA presence; management address and whether it survives bridging; which TV
services depend on the gateway.

### UBC1322 (FG016)
Whether Optimum supports bridge mode and on which firmware; the designated port;
whether MoCA on the AA variant still feeds TV when bridged; voice continuity under
bridge; whether AA and BA reset differently.

### UBC1326 (FG017)
The active bridge port (a single community report says port 1, with an inconclusive WAN
outcome); whether a local bridge menu exists or only ISP provisioning; hardware variants
with differing MoCA capability; TV survival under bridge; whether the reported Info/WPS
Wi-Fi disable method is real.

### Customer-owned DOCSIS 3.1 (FG018)
Whether Optimum accepts the specific S33 or S34 revision on a given account; local
upstream split and whether the S34 filters help; IP TV box dependencies on the old
gateway; firmware and DOCSIS status page; per-model port behavior under load.

### Fiber Gateway GR140DG (FG021)
Whether Optimum provisions a bridged or BYOR handoff and on which firmware; which LAN port
it lands on; whether the bridge survives an OLT-driven software update; whether television
works through a bridge; whether voice survives; what the GR140DGM designator changes. The
supplier manual (4.2-2, 2020-10) was read and settles the interfaces, not any of these.

### Fiber Gateway GR240BG (FG022)
Whether Optimum provisions a bridged handoff and on which firmware; the handoff port (two
community claims conflict); whether the model is still installed or retired; television and
voice behavior under a bridge; the local management address, which the manual does not
print. The supplier manual (4.1-6, 2018-01) was read and settles the interfaces, not any of
these.

### Legacy Cablevision TV (FG019)
Exact Samsung and Scientific Atlanta model inventory; whether any interactive service
depends on the Optimum router; whether a retirement date exists and whether an existing
box can still be activated; whether an unused set-top Ethernet port is active; whether
local DVR recording in an SA8300-family unit survives a network change; field validation
and photographs. None of it is documented; the guide carries no Manufacturer-confirmed
claim.

### Legacy TV (FG007)
No per-model interface data for any QIP or CHS unit; P1/P2/-P2 suffix meaning; which
Cisco unit is the DVR; which QIP models support multiroom; whether any retired box still
serves an unmigrated account; whether the QIP7000 architecture description transfers to
other QIP models.

### Quantum TV VMS1100 / IPC1100 (FG008)
Standalone MoCA adapter interoperability; MoCA negotiation parameters; DHCP persistence on a
retained Verizon router; remote DVR and app parity; whether an IPC can run over Ethernet
(not approved); revisions and port speeds; which accounts still qualify for the 1100
family.

### Fios TV One VMS4100 / IPC4100 (FG009)
Standalone MoCA adapter interoperability; activation without the Verizon router; remote DVR
and app parity; wireless Mini operation on third-party Wi-Fi; DHCP and MoCA persistence on a
retained router; which of CR1000A/B, G3100, G1100 differ in bridge settings; revisions and
port speeds.

### Gateway 5 (FG023)
The designation does not identify the hardware. Which models ship as "Gateway 5" beyond
the UBC1322BA00 label example; whether Optimum provisions a bridge on it and on which
port; whether the BA variant's lack of MoCA is what limits TV; the TV Box and Altice One
Mini behavior behind a third-party router; voice continuity under a bridge. No port
speeds, DOCSIS revision or radio standard are documented and none are inferred.

### Gateway 6 (FG024)
Manufacturer and model of the six-light and ten-light boxes; whether "Gateway 6" is
coax-only; whether the ten-light Fiber Gateway 6 is the same hardware as the Max; bridge
availability and handoff port on either box; Extender 6 and TV survival on a third-party
router; voice behavior. The one documented discriminator is the light count.

### Fiber Gateway 6 Max (FG025)
Hardware model; relationship to "Fiber Gateway 6" and any "6E" wording; which port is the
handoff and at what rate (community reports contradict: multi-gigabit versus 1 Gbps);
whether Optimum provisions bridge on every account; TV and voice under a bridge; the
throughput a given replacement router actually passes; whether a bridge survives a
firmware update. No Optimum document supports any of these.

### Fios TV+ VMS4100ATV / Stream (FG010)
Are the product designations correct; standalone MoCA adapter operation; CR1000A/B
substitution for the G1100 bridge; endpoint adapter compatibility; G1100 DHCP persistence;
remote DVR and TV Home app parity; link rates and port labels; firmware persistence;
activation without the Verizon router.

---

## What would move this register

| Action | Resolves |
|---|---|
| One sanitized field report per guide | U7, plus the guide's own procedure claims |
| A retrieved, citable manufacturer document per device | The Manufacturer-confirmed backlog |
| A firmware-aware field report | U3 |
| A revision identification method (label photo, model plate) | U4 |
| Any confirmed bridge-mode result | U1 — the big one |
| One TV site with a recorded acceptance run (FG009 first: coax Minis are the simplest) | U5, U8, U9 |
| One confirmed Optimum-provisioned bridge on a TG1672G or Ubee gateway, with the handoff port recorded | U12 |
| A retrieved, dated Optimum certified-modem page | U13, and the eligibility rows across FG012–FG018 |
| A retrieved Verizon TV+ setup document | U11; FG010 already carries 8 Manufacturer-confirmed interface rows from form 01-24, and a dated document would settle the rest |

**No entry here may be closed by argument.** It closes with evidence, per
[`VERIFICATION-STANDARDS.md`](../VERIFICATION-STANDARDS.md).

---

_Last updated: 2026-12-11_
