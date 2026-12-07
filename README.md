# ISP Router Bypass Field Guides

**v0.1 — Preliminary research. Not field-tested.**

> ## ⚠ Read this before anything else
>
> **No procedure in this repository has been tested on a real installation.**
>
> - **Field reports received: zero.** Every guide carries a `[Field-verified]` count of 0.
> - **12 official documents inspected** (11 with a recorded SHA-256 hash, 1 read as text only).
>   Everything else is `[Community-reported]` or `[Unresolved]`.
> - The register in [`docs/UNRESOLVED-REGISTER.md`](docs/UNRESOLVED-REGISTER.md) lists more
>   open questions than answers — deliberately.
>
> What you are reading is **documented findings** — what manuals say and what users report —
> and **not** a set of **field-tested procedures**. Do not follow a bypass procedure expecting
> it to work, and do not try one on a connection you depend on without a way back to the stock
> configuration. Where a guide marks a step `[Unresolved]`, that step has never been confirmed
> to work by anyone.
>
> Read [`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md) before relying on any claim.

---

## What this repository is

This repository documents how residential internet equipment supplied by **Verizon Fios** and
**Optimum** (formerly Cablevision) behaves when a customer wants to use their own router instead
of the ISP's. It records what each device is, which settings it exposes, what is known about
stepping it aside or putting it into a pass-through role, and — frankly — what is still unknown.
It does not sell a topology, recommend a vendor, or claim that any given setup works. It is a
reference to be corrected, not a recipe to be followed. The geographic focus is Long Island, New
York, because that is where the evidence base exists, but the hardware is not Long Island–specific.
The project is independent and not affiliated with any ISP or equipment manufacturer.

---

## Start here

| If you want to… | Go to |
|---|---|
| Find the guide for a specific box | [`docs/EQUIPMENT-INDEX.md`](docs/EQUIPMENT-INDEX.md) — model-by-model index |
| See everything still unknown | [`docs/UNRESOLVED-REGISTER.md`](docs/UNRESOLVED-REGISTER.md) — the research register |
| Understand the evidence labels | [Evidence classifications](#evidence-classifications) below, then [`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md) |
| Know what is in v0.1 | [`CHANGELOG.md`](CHANGELOG.md) — release notes |
| Contribute a correction or a field report | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| See where the documents came from | [`sources/`](sources/) — provenance and hashes |
| Read the contribution rules | [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) |

---

## The 25 field guides

Every guide is linked below. Each states its own evidence section; none is field-tested. Guides
marked *(retired)* document equipment no longer issued and contain no bypass procedure.

### Verizon Fios — routers (6)

| Guide | Device |
|---|---|
| FG001 | [Fios Router CR1000A](docs/verizon-fios/cr1000a.md) |
| FG002 | [Fios Router CR1000B](docs/verizon-fios/cr1000b.md) |
| FG003 | [Fios Home Router G3100](docs/verizon-fios/g3100.md) |
| FG004 | [Quantum Gateway G1100](docs/verizon-fios/g1100.md) |
| FG005 | [Actiontec MI424WR](docs/verizon-fios/mi424wr.md) |
| FG006 | [Westell 9100EM](docs/verizon-fios/westell-9100em.md) |

### Verizon Fios — television (4)

| Guide | Device |
|---|---|
| FG007 | [Legacy Fios television equipment *(retired)*](docs/verizon-fios/legacy-tv.md) |
| FG008 | [Fios Quantum TV: ARRIS VMS1100 / IPC1100](docs/verizon-fios/vms1100-ipc1100.md) |
| FG009 | [Fios TV One: ARRIS VMS4100 / IPC4100](docs/verizon-fios/vms4100-ipc4100.md) |
| FG010 | [Fios TV+: VMS4100ATV / Stream TV](docs/verizon-fios/fios-tv-plus.md) |

### Optimum — cable modems (3)

| Guide | Device |
|---|---|
| FG011 | [ARRIS TM1602G](docs/optimum-cablevision/tm1602g.md) |
| FG012 | [ARRIS TM3402](docs/optimum-cablevision/tm3402.md) |
| FG018 | [Customer-owned DOCSIS 3.1 modems (ARRIS S33 / S34)](docs/optimum-cablevision/customer-owned-docsis31.md) |

### Optimum — cable gateways (7)

| Guide | Device |
|---|---|
| FG013 | [Sagemcom F@st 5260CV](docs/optimum-cablevision/sagemcom-5260cv.md) |
| FG014 | [ARRIS TG1672G](docs/optimum-cablevision/tg1672g.md) |
| FG015 | [Ubee UBC1319](docs/optimum-cablevision/ubc1319.md) |
| FG016 | [Ubee UBC1322 (AA / BA variants)](docs/optimum-cablevision/ubc1322.md) |
| FG017 | [Ubee UBC1326](docs/optimum-cablevision/ubc1326.md) |
| FG023 | [Optimum Gateway 5 *(marketing designation)*](docs/optimum-cablevision/gateway-5.md) |
| FG024 | [Optimum Gateway 6, coax and fiber](docs/optimum-cablevision/gateway-6.md) |

### Optimum — fiber gateways (3)

| Guide | Device |
|---|---|
| FG021 | [Altice Labs Fiber Gateway GR140DG](docs/optimum-cablevision/gr140dg.md) |
| FG022 | [Altice Labs Fiber Gateway GR240BG](docs/optimum-cablevision/gr240bg.md) |
| FG025 | [Optimum Fiber Gateway 6 Max](docs/optimum-cablevision/gateway-6-max.md) |

### Optimum — television and combined equipment (2)

| Guide | Device |
|---|---|
| FG019 | [Legacy Cablevision television equipment *(retired)*](docs/optimum-cablevision/legacy-cablevision-tv.md) |
| FG020 | [Altice One / Altice One Mini](docs/optimum-cablevision/altice-one.md) |

That is 25 guides: 10 Verizon Fios and 15 Optimum. Sub-model rows (for example UBC1322AA / BA,
SURFboard S33 / S34) live inside their parent guide and are enumerated in
[`docs/EQUIPMENT-INDEX.md`](docs/EQUIPMENT-INDEX.md).

Cross-ISP background material (terminology, topology) is planned in
[`docs/general/`](docs/general/README.md) but deliberately **not published yet** — the decision
framework waits for field evidence that does not exist.

---

## Evidence classifications

Every technical claim carries exactly one of five labels. A claim without one is a defect.
Definitions, requirements, and how a label changes are in
[`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md).

| Classification | Meaning |
|---|---|
| **Manufacturer-confirmed** | Stated in an official manufacturer or ISP document that was actually opened and read |
| **Field-verified** | Reproduced on the named hardware and documented with model, revision, firmware, date, steps and observed result |
| **Independently corroborated** | Two or more unconnected reporters describe the same behavior |
| **Community-reported** | A single credible report, not yet reproduced |
| **Unresolved** | An open question. **Not a procedure** — do not attempt it |

Current state: **zero** Field-verified claims anywhere, one family of guides (FG012–FG018) with no
Manufacturer-confirmed claim at all, and two retired-equipment guides with no bypass procedure
whatsoever. Per-guide counts are in the [status summary](docs/UNRESOLVED-REGISTER.md#status-summary)
of the register.

---

## Scope

**Verizon Fios and Optimum (formerly Cablevision) residential services, Long Island, New York.**

Equipment and service configurations vary by franchise area. Long Island deployments are the ones
this project can speak to with what evidence it has. Contributions from elsewhere are welcome where
the same equipment and service profile applies, but the hardware and service context must be stated
explicitly.

**No other ISPs are in scope.** Adding one is a maintainer decision, not a contributor initiative —
see [`CONTRIBUTING.md`](CONTRIBUTING.md).

Router-agnostic by design. Guides describe ISP-side behavior and the constraints it imposes; they
do not prescribe a replacement vendor.

---

## Repository layout

```
README.md                  This file — entry point and guide index
CHANGELOG.md               Release notes (Keep a Changelog)
CONTRIBUTING.md            How to contribute; the redaction rule
VERIFICATION-STANDARDS.md  The five classifications, in full
LICENSING.md               Licensing policy
CODE_OF_CONDUCT.md
docs/
  EQUIPMENT-INDEX.md       Model-by-model index of all 25 guides
  UNRESOLVED-REGISTER.md   Every open question, consolidated
  verizon-fios/            10 Verizon Fios guides
  optimum-cablevision/     15 Optimum guides
  general/                 Cross-ISP material (not published yet)
field-reports/             Sanitized reports from real installations (currently empty)
equipment-images/          Photographs (none included — see LICENSING.md)
sources/                   Provenance: inspected documents and SHA-256 hashes
.github/                   Issue and PR templates
tools/                     Validators that check the guides' evidence markers
```

---

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request. In short:

- **Never publish credentials, account numbers, addresses, or identifying photographs.**
- Every technical claim needs an evidence classification.
- Field reports must state the exact hardware, revision, and firmware you worked on.
- Corrections are treated as first-class contributions.

A single field report against any one of the 25 guides would be the most useful thing this project
has received to date. The [Verified field installation](.github/ISSUE_TEMPLATE/verified-field-installation.md)
template is the route.

By participating you agree to the [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

---

## Licensing

Original documentation in this repository is licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The
full text is in [`LICENSE`](LICENSE).

Attribution form to use when reusing this material:

> Based on *ISP Router Bypass Field Guides* by the Router Bypass Project, licensed CC BY 4.0. Changes were made.

Third-party material, if ever added, retains its original license and is never relicensed. See
[`LICENSING.md`](LICENSING.md) and [`sources/`](sources/). **No third-party photographs are
included.**

---

## Independence

This is an independent, community project. It is not affiliated with, endorsed by, sponsored by, or
acting on behalf of any ISP, equipment manufacturer, or managed-service provider. ISP and product
names are used descriptively and remain the property of their respective owners.

---

## No warranty

The guides describe documented findings on specific hardware at a specific time, and nothing more.
Firmware changes. Configurations differ. **No procedure here has been tested on a live
installation. Verify anything before relying on it, and keep a route back to the original
configuration.** See [`LICENSE`](LICENSE) for the full disclaimer.
