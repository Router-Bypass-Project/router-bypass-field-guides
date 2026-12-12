# 2026-03-01-verizon-fios-tw-210x-a.md — Verizon Fios 5 Gig, ONT direct to customer router

**Published field report FR-002**
**Equipment:** Verizon Fios TW-210X-A ONT · **ISP:** Verizon Fios, Long Island, NY
**Install performed:** March 2026 · **Recorded:** 2026-12-11
**Classification:** `[Community-reported]` — firsthand, single installation

---

## What this report shows

A Verizon Fios 5 Gig internet-only installation where the ONT hands off **directly** to a
customer-owned router over Ethernet. No Verizon router was present or required. The customer
router obtained a public IPv4 address by DHCP with **no VLAN tagging, MAC cloning, bridge-mode
configuration or special WAN settings**.

**What it does not show.** The ONT hardware revision and firmware were not recorded, and ONT
firmware is not customer-accessible on Fios. See *Limits of this evidence* below — that is why
this report is published at community level rather than field-verified.

**This is not a bridge-mode procedure.** The ONT does not route, so there is nothing to bridge.
The distinction matters when reading this alongside the cable-gateway reports in this
directory, where bridge provisioning is the whole exercise.

---

## Configuration

| Item | Detail |
|---|---|
| ISP | Verizon Fios, Long Island, NY |
| Service | 5 Gig, internet-only |
| ONT | Verizon TW-210X-A |
| Handoff | RJ45 Ethernet, direct to router WAN |
| Customer router | Any router that terminates WAN by DHCP |
| WAN address | Public IPv4, obtained by DHCP |
| Television | Not subscribed |
| Telephone | Not subscribed |
| ONT hardware revision | **Not recorded** |
| ONT firmware | **Not recorded** — not customer-accessible |

The customer router is deliberately not named in the procedure. Nothing here depends on which
router is used, provided it terminates a DHCP WAN. The specific model used on this installation
is **not recorded** — neither this report nor the related guide (FG027) identifies it.

---

## Steps performed

1. Confirmed Ethernet was already provisioned on the existing ONT.
2. Verizon performed an **on-site ONT replacement and upgrade** for the 5 Gig tier. This is a
   Verizon-side hardware action, not a customer step.
3. The Verizon technician provisioned the replacement ONT **directly to the customer-owned
   router**, which was present and connected at the time.
4. **No Verizon router was used** for activation or testing.
5. The customer router obtained a **public IPv4 address by DHCP**.
6. No VLAN tagging, MAC cloning, bridge mode or special WAN configuration was applied.

---

## Observed result

- Direct ONT-to-router Ethernet connection
- WAN port 5 (RJ45) negotiated at **10 GbE**
- Integrated router speed test: **3,449 Mbps down / 6,396 Mbps up**
- Operationally stable since **March 2026**

**These figures are a single test and are not explained.** The upload measurement exceeds
both the nominal 5 Gig tier and the download figure. That is recorded here as observed,
not explained away: the cause was not determined.

---

## Repeatability

**Not repeated.** One installation, reported by the person who performed it. One successful
attempt is weak evidence, and it is published as such.

---

## Surprises

**Nothing to bridge.** The instinct carried over from cable installations — request bridge
mode, remove the ISP router — does not apply. Where an ONT is already Ethernet-provisioned
and does not route, the entire procedure is a cable and a DHCP WAN.

**No ISP router ever appeared.** For a 5 Gig upgrade the technician provisioned the
replacement ONT straight onto third-party equipment, which differs from the cable-gateway pattern.


---

## Limits of this evidence

**Hardware revision and firmware unknown.** Neither was recorded, and ONT firmware is not
exposed to the customer on Fios. Without both, the report cannot reach the field-verified bar
in [`VERIFICATION-STANDARDS.md`](../VERIFICATION-STANDARDS.md) section 2.

**One installation.** No repeatability evidence.

**Internet-only.** Nothing here establishes anything about Fios TV or voice behaviour on this
ONT, and no inference has been made from other Fios equipment.

**Speed figures are a single test**, not a sustained measurement.

---

## Related guide

[`docs/verizon-fios/tw-210x-a.md`](../docs/verizon-fios/tw-210x-a.md) carries the equipment
detail, the topology, and the open questions this report leaves behind.

---

## Sanitization

No IP addresses, MAC addresses, serial numbers, account identifiers, SSIDs, credentials or
precise locations appear in this report. Supporting evidence — ONT photograph, device
inventory and gateway screenshots — exists but is not reproduced here, because it cannot be
published without disclosing identifiers.
