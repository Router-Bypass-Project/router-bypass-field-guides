# Equipment Index

**v0.2.2 — Preliminary.** Of the 27 numbered guides, FG001–FG025 are converted and FG026–FG027 are published from field reports; none is field-verified.
Start at [README.md](../README.md) if you are new to the repository.

Consolidated index of all 27 equipment field guides in this repository. These are the
twenty-seven numbered guides FG001-FG027; a further row is a named sub-model or variant of
one of them. Of the 27 numbered guides, FG001–FG025 are marked **converted**: reworked
into this repository's format with evidence classifications. The remaining two, FG026 and
FG027, are marked **published**: written directly from firsthand field reports.

The guides were converted to this format in successive batches, and the conversion
history is recorded in [`CHANGELOG.md`](../CHANGELOG.md). Conversion notes:

- **Optimum cable modems and gateways (FG012-FG018).** Four sub-model rows were added
  across two guides: UBC1322AA and UBC1322BA for the documented MoCA split in FG016, and
  SURFboard S33 and S34 for FG018. A sub-model row is added only where the source names a
  variant with a different capability, not for every suffix seen in the field.
- **Optimum legacy television and fiber gateways (FG019, FG021, FG022).** No
  sub-model rows were added: the source names a Samsung HD set-top family and a
  Scientific Atlanta family including an SA8300, and the two gateway manuals do not
  enumerate variants, so rowing them would assert a capability difference nobody has
  documented. FG021 and FG022 name Altice Labs as manufacturer because that is the
  manufacturer printed on the manuals obtained for them.
- **Optimum current gateways by marketing name (FG023-FG025).** No sub-model rows
  were added: where the provider does not identify the hardware there is no variant
  to enumerate. FG023 records the one model the provider's own install guide ties to
  the name (Ubee UBC1322BA00); FG024 and FG025 treat hardware identification as
  their central open question rather than inventing a model.

**Reading this table.** "Guide file" is the path of the guide inside this repository.
A dash means no guide exists for that row yet. Model names are reproduced as the cited
sources give them; where a designation is a marketing name rather than a unique model
(Gateway 5), the table says so.

| Guide ID | Manufacturer | Model | Guide file | ISP | Category | Status |
|---|---|---|---|---|---|---|
| FG001 | Verizon | [Fios Router CR1000A](verizon-fios/cr1000a.md) | `docs/verizon-fios/cr1000a.md` | Verizon Fios | Router | converted |
| FG002 | Verizon | [Fios Router CR1000B](verizon-fios/cr1000b.md) | `docs/verizon-fios/cr1000b.md` | Verizon Fios | Router | converted |
| FG003 | Verizon | [Fios Home Router G3100](verizon-fios/g3100.md) | `docs/verizon-fios/g3100.md` | Verizon Fios | Router | converted |
| FG004 | Verizon | [Quantum Gateway G1100](verizon-fios/g1100.md) | `docs/verizon-fios/g1100.md` | Verizon Fios | Router | converted |
| FG005 | Actiontec | [MI424WR](verizon-fios/mi424wr.md) | `docs/verizon-fios/mi424wr.md` | Verizon Fios | Router | converted |
| FG006 | Westell | [9100EM](verizon-fios/westell-9100em.md) | `docs/verizon-fios/westell-9100em.md` | Verizon Fios | Router | converted |
| FG007 | Motorola / Cisco | [Legacy Fios television equipment](verizon-fios/legacy-tv.md) | `docs/verizon-fios/legacy-tv.md` | Verizon Fios | Television (retired) | converted |
| FG008 | ARRIS | [Fios Quantum TV: VMS1100 / IPC1100](verizon-fios/vms1100-ipc1100.md) | `docs/verizon-fios/vms1100-ipc1100.md` | Verizon Fios | Television media server / client | converted |
| FG009 | ARRIS | [Fios TV One: VMS4100 / IPC4100](verizon-fios/vms4100-ipc4100.md) | `docs/verizon-fios/vms4100-ipc4100.md` | Verizon Fios | Television media server / client | converted |
| FG010 | Verizon | [Fios TV+: VMS4100ATV / Stream TV](verizon-fios/fios-tv-plus.md) | `docs/verizon-fios/fios-tv-plus.md` | Verizon Fios | Television media server / IP endpoint | converted |
| FG007a | Motorola | QIP2500 / QIP2708 / QIP6200 / QIP6416 / QIP7100 / QIP7216 / QIP7232 | covered by `docs/verizon-fios/legacy-tv.md` | Verizon Fios | Set-top (retired) | sub-model of FG007 |
| FG007b | Cisco | CHS335 / CHS435 | covered by `docs/verizon-fios/legacy-tv.md` | Verizon Fios | Set-top / DVR (retired) | sub-model of FG007 |
| FG007c | Motorola | DCT700 digital adapter / CableCARD | covered by `docs/verizon-fios/legacy-tv.md` | Verizon Fios | Digital adapter / conditional access (retired) | sub-model of FG007 |
| FG008a | ARRIS | VMS1100 | covered by `docs/verizon-fios/vms1100-ipc1100.md` | Verizon Fios | Television media server | sub-model of FG008 |
| FG008b | ARRIS | IPC1100 | covered by `docs/verizon-fios/vms1100-ipc1100.md` | Verizon Fios | Television IP client | sub-model of FG008 |
| FG009a | ARRIS | VMS4100 | covered by `docs/verizon-fios/vms4100-ipc4100.md` | Verizon Fios | Television media server | sub-model of FG009 |
| FG009b | ARRIS | IPC4100 (Fios TV One Mini) | covered by `docs/verizon-fios/vms4100-ipc4100.md` | Verizon Fios | Television Mini client | sub-model of FG009 |
| FG010a | Verizon | VMS4100ATV (designation unverified) | covered by `docs/verizon-fios/fios-tv-plus.md` | Verizon Fios | Television media server | sub-model of FG010 |
| FG010b | Verizon | Fios TV+ Stream box (designation unverified) | covered by `docs/verizon-fios/fios-tv-plus.md` | Verizon Fios | Television IP endpoint | sub-model of FG010 |
| FG010c | Verizon | Stream TV MoCA adapter (designation unverified) | covered by `docs/verizon-fios/fios-tv-plus.md` | Verizon Fios | Wired endpoint adapter | sub-model of FG010 |
| FG011 | ARRIS | [TM1602G](optimum-cablevision/tm1602g.md) | `docs/optimum-cablevision/tm1602g.md` | Optimum | Cable modem | converted |
| FG012 | ARRIS | [TM3402](optimum-cablevision/tm3402.md) | `docs/optimum-cablevision/tm3402.md` | Optimum | Cable modem | converted |
| FG013 | Sagemcom | [F@st 5260CV](optimum-cablevision/sagemcom-5260cv.md) | `docs/optimum-cablevision/sagemcom-5260cv.md` | Optimum | Router (not a modem) | converted |
| FG014 | ARRIS | [TG1672G](optimum-cablevision/tg1672g.md) | `docs/optimum-cablevision/tg1672g.md` | Optimum | Cable gateway | converted |
| FG015 | Ubee | [UBC1319](optimum-cablevision/ubc1319.md) | `docs/optimum-cablevision/ubc1319.md` | Optimum | Cable gateway | converted |
| FG016 | Ubee | [UBC1322](optimum-cablevision/ubc1322.md) | `docs/optimum-cablevision/ubc1322.md` | Optimum | Cable gateway | converted |
| FG016a | Ubee | UBC1322AA (MoCA present) | covered by `docs/optimum-cablevision/ubc1322.md` | Optimum | Cable gateway variant | sub-model of FG016 |
| FG016b | Ubee | UBC1322BA (MoCA absent) | covered by `docs/optimum-cablevision/ubc1322.md` | Optimum | Cable gateway variant | sub-model of FG016 |
| FG017 | Ubee | [UBC1326](optimum-cablevision/ubc1326.md) | `docs/optimum-cablevision/ubc1326.md` | Optimum | Cable gateway | converted |
| FG018 | Various | [Customer-owned DOCSIS 3.1 modems (ARRIS S33 / S34)](optimum-cablevision/customer-owned-docsis31.md) | `docs/optimum-cablevision/customer-owned-docsis31.md` | Optimum | Cable modem (customer-owned) | converted |
| FG018a | ARRIS | SURFboard S33 | covered by `docs/optimum-cablevision/customer-owned-docsis31.md` | Optimum | Cable modem (customer-owned) | sub-model of FG018 |
| FG018b | ARRIS | SURFboard S34 (switchable upstream split) | covered by `docs/optimum-cablevision/customer-owned-docsis31.md` | Optimum | Cable modem (customer-owned) | sub-model of FG018 |
| FG019 | Various | [Legacy Cablevision television equipment](optimum-cablevision/legacy-cablevision-tv.md) | `docs/optimum-cablevision/legacy-cablevision-tv.md` | Optimum | Television | converted |
| FG020 | Altice | [Altice One / Altice One Mini](optimum-cablevision/altice-one.md) | `docs/optimum-cablevision/altice-one.md` | Optimum | Combined television and gateway | converted |
| FG021 | Altice Labs | [Fiber Gateway GR140DG](optimum-cablevision/gr140dg.md) | `docs/optimum-cablevision/gr140dg.md` | Optimum | Fiber gateway | converted |
| FG022 | Altice Labs | [Fiber Gateway GR240BG](optimum-cablevision/gr240bg.md) | `docs/optimum-cablevision/gr240bg.md` | Optimum | Fiber gateway | converted |
| FG023 | Optimum | [Gateway 5 (marketing designation)](optimum-cablevision/gateway-5.md) | `docs/optimum-cablevision/gateway-5.md` | Optimum | Cable gateway (identification) | converted |
| FG024 | Optimum | [Gateway 6 (coax and fiber)](optimum-cablevision/gateway-6.md) | `docs/optimum-cablevision/gateway-6.md` | Optimum | Gateway | converted |
| FG025 | Optimum | [Fiber Gateway 6 Max](optimum-cablevision/gateway-6-max.md) | `docs/optimum-cablevision/gateway-6-max.md` | Optimum | Fiber gateway | converted |
| FG026 | Ubee | [UBC1338](optimum-cablevision/ubc1338.md) | `docs/optimum-cablevision/ubc1338.md` | Optimum | Cable gateway | published |
| FG027 | Not established (Verizon-supplied) | [TW-210X-A ONT](verizon-fios/tw-210x-a.md) | `docs/verizon-fios/tw-210x-a.md` | Verizon Fios | ONT | published |
---

## Status notes

- **FG013 device class.** The index records FG013 as a router, not a modem, because
  `sagemcom-5260cv.md` section 1 records the unit as a Wi-Fi router that is not a DOCSIS
  modem and not a telephony endpoint, and none of its three section 14 sources was opened
  to establish anything further. The previous "cable modem / gateway" wording asserted
  more than any source supports.

- **Converted (25 of 27).** All of FG001 through FG025. Every numbered source guide has
  been reworked into this repository's format with the five evidence classifications.
  The count is taken from the table, not typed. Each converted guide carries the full
  evidence-marker discipline defined in
  [`VERIFICATION-STANDARDS.md`](../VERIFICATION-STANDARDS.md), and section 13 of each is
  machine-checked against the markers actually present in the guide body.
- **Published (2).** FG026 (Ubee UBC1338) and FG027 (TW-210X-A ONT) were not converted from
  a research document; each was written from a published field report (FR-001, FR-002) and is
  labelled `[Community-reported]`. "Published" means it went straight to release from firsthand
  evidence, bypassing the conversion pipeline that FG001–FG025 went through.
- **Not converted (0).** No numbered source guide remains unconverted. The underlying
  research documents themselves are not part of this repository and are never modified here.
- **Optimum cable guides (FG012-FG018).** None reaches `[Manufacturer-confirmed]`. In
  every case the manufacturer or ISP document is named in section 14 but was not
  retrieved, dated or quoted, so interface figures are recorded as
  `[Community-reported]` and behavior, procedure, eligibility and firmware are
  `[Unresolved]`. See each guide's section 14 before citing anything from them.
- **Television guides (FG007-FG010).** FG009 (VMS4100/IPC4100) carries no
  Manufacturer-confirmed claim: no manual for that hardware could be obtained. FG007
  documents retired equipment and contains no bypass procedure at all. FG008 and FG010 do
  carry Manufacturer-confirmed hardware claims, quoted from the ARRIS VMS1100 manual and
  the Fios TV+ setup instructions respectively; their behavior and procedure claims remain
  Unresolved. See each guide's section 14 before citing anything from them.
- **Unverified designations.** The "VMS4100ATV" and "Stream TV" names in FG010 are reproduced
  exactly as the source gives them and are marked unverified. Do not treat them as confirmed
  product names.
- **No field-verified claims.** No guide in this repository currently contains a
  claim at the field-verified level. FG026 (Ubee UBC1338) is the first guide to record a
  firsthand field installation, but it is published as `[Community-reported]` because the
  gateway hardware revision and firmware were not recorded. See each guide's section 13.

## Scope

This index covers Verizon Fios and Optimum (formerly Cablevision) residential
equipment, with Long Island, New York deployments as the primary emphasis. Extending
the index to another ISP requires a separate decision — see `VERIFICATION-STANDARDS.md`.

## License

Original documentation in this repository is licensed CC BY 4.0. See
[`LICENSING.md`](../LICENSING.md).
