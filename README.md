# ISP Router Bypass Field Guides

**v0.2.2 — Preliminary research. Two field reports published.**

> ## ⚠ Read this before anything else
>
> **Two procedures have been performed on real installations. 25 of the 27 guides have no
> documented installation, and no guide is Field-verified.**
>
> - **Field reports received: two.**
>   [`FR-001`](field-reports/2026-08-01-optimum-ubc1338.md) — Optimum enabling bridge
>   mode remotely on a Ubee UBC1338.
>   [`FR-002`](field-reports/2026-03-01-verizon-fios-tw-210x-a.md) — Verizon Fios 5 Gig,
>   TW-210X-A ONT direct to a customer router.
>   Both are published under `[Community-reported]`: single installations where hardware
>   revision and firmware were not recorded, so every guide still carries a
>   `[Field-verified]` count of 0.
> - **15 official documents inspected** (13 with a full SHA-256, 1 with a prefix only,
>   1 read as text only).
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

You are reading a set of 27 reference guides to the equipment **Verizon Fios** and **Optimum**
(formerly Cablevision) put in residential homes, written for the person standing in front of
the box. Each guide says what the device is, what its ports and settings actually do, what is
documented about stepping it aside or putting it into a pass-through role, and what nobody has
established yet.

The problem this addresses is mundane and common. A customer buys their own router, or needs
the ISP box to stop interfering with a firewall, a VPN, or a set of wired TVs, and there is no
single place that says how the hardware behaves. Forums carry fragments; the manuals bury the
relevant line on page 90; the provider's support script assumes the customer does not care. The
guides assemble that into one page per model, with the evidence label on every technical claim
and the underlying documents cited in section 14.

**Who it is for**

- **Technicians and installers** who walk up to a box they have not seen before and need to know,
  quickly, which model it is, what it will and will not pass through, and which questions are
  still open before they promise a customer an outcome.
- **AV and system integrators** doing structured wiring, whole-home video, or managed networks
  where the ISP gateway sits between them and a working design.
- **Experienced homeowners** who know what a bridge is and want the same information without
  reading six manuals.

**What it is not.** It does not sell a topology, recommend a router vendor, or claim that any
given setup works. It is a reference to be corrected, not a recipe to be followed. The geographic
focus is Long Island, New York, because that is where the evidence base exists, but the hardware
is not Long Island–specific. The project is independent and not affiliated with any ISP or
equipment manufacturer.

**How to read a guide.** Section 1 is hardware and identity. Sections 2 through 12 cover the
connection, the settings the box exposes, and each known way of putting it into a pass-through
role. Each claim is tagged with one of [five evidence classifications](#evidence-classifications).
Section 13 counts them; section 14 cites the documents they rest on. If a step is marked
[Unresolved], nobody has shown that it works — treat it as a question, not an instruction.

---

## Start here

| If you want to… | Go to |
|---|---|
| Find the guide for a specific box | [`docs/EQUIPMENT-INDEX.md`](docs/EQUIPMENT-INDEX.md) — model-by-model index |
| See everything still unknown | [`docs/UNRESOLVED-REGISTER.md`](docs/UNRESOLVED-REGISTER.md) — the research register |
| Understand the evidence labels | [Evidence classifications](#evidence-classifications) below, then [`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md) |
| Know what changed in the latest release | [`CHANGELOG.md`](CHANGELOG.md) — release notes |
| Report what you saw on your own equipment | [Submit a field report](#how-to-submit-something-in-plain-english) — no Git needed |
| Contribute a correction or a field report | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| See where the documents came from | [`sources/`](sources/) — provenance and hashes |
| Read the contribution rules | [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) |

---

## The 27 field guides

Every guide is linked below. Each states its own evidence section; two carry a firsthand field
experience and the rest are untested. Guides
marked *(retired)* document equipment no longer issued and contain no bypass procedure.

### Verizon Fios — routers and ONT (7)

| Guide | Device |
|---|---|
| FG001 | [Fios Router CR1000A](docs/verizon-fios/cr1000a.md) |
| FG002 | [Fios Router CR1000B](docs/verizon-fios/cr1000b.md) |
| FG003 | [Fios Home Router G3100](docs/verizon-fios/g3100.md) |
| FG004 | [Quantum Gateway G1100](docs/verizon-fios/g1100.md) |
| FG005 | [Actiontec MI424WR](docs/verizon-fios/mi424wr.md) |
| FG006 | [Westell 9100EM](docs/verizon-fios/westell-9100em.md) |
| FG027 | [Verizon Fios TW-210X-A ONT](docs/verizon-fios/tw-210x-a.md) *(firsthand field report)* |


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

### Optimum — cable gateways (8)

| Guide | Device |
|---|---|
| FG013 | [Sagemcom F@st 5260CV](docs/optimum-cablevision/sagemcom-5260cv.md) |
| FG014 | [ARRIS TG1672G](docs/optimum-cablevision/tg1672g.md) |
| FG015 | [Ubee UBC1319](docs/optimum-cablevision/ubc1319.md) |
| FG016 | [Ubee UBC1322 (AA / BA variants)](docs/optimum-cablevision/ubc1322.md) |
| FG017 | [Ubee UBC1326](docs/optimum-cablevision/ubc1326.md) |
| FG023 | [Optimum Gateway 5 *(marketing designation)*](docs/optimum-cablevision/gateway-5.md) |
| FG024 | [Optimum Gateway 6, coax and fiber](docs/optimum-cablevision/gateway-6.md) |
| FG026 | [Ubee UBC1338](docs/optimum-cablevision/ubc1338.md) *(firsthand field report)* |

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

That is 27 guides: 11 Verizon Fios and 16 Optimum. Sub-model rows (for example UBC1322AA / BA,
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

Current state: **zero** Field-verified claims anywhere, twelve guides with no
Manufacturer-confirmed claim at all (FG009, FG012–FG019, FG025, FG026 and FG027), and two retired-equipment guides with no bypass procedure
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
LICENSE                    The full CC BY 4.0 licence text
CODE_OF_CONDUCT.md
docs/
  EQUIPMENT-INDEX.md       Model-by-model index of all 27 guides
  UNRESOLVED-REGISTER.md   Every open question, consolidated
  verizon-fios/            11 Verizon Fios guides
  optimum-cablevision/     16 Optimum guides
  general/                 Cross-ISP material (not published yet)
field-reports/             Sanitized reports from real installations (2 published)
equipment-images/          Photographs (none included — see LICENSING.md)
sources/                   Provenance: inspected documents and SHA-256 hashes
.github/                   Issue and PR templates, and the forms linked in "How to submit"
tools/                     Validators that check the guides' evidence markers
```

---

## How to submit something in plain English

**You do not need to know Git, and you do not need an account on this machine.** Everything
below happens in a browser on github.com. A free GitHub account is all it takes; it is free and
takes about a minute if you do not already have one.

There are five forms, one per kind of contribution. All five are GitHub *issues* — a form you
fill in and submit. Be aware of what that means: **a GitHub issue is public the moment you submit
it, before any maintainer sees it.** Your submission is visible to anyone immediately; a maintainer
review happens afterwards, and it cannot un-publish text that was posted. This is exactly why the
redaction rule below matters — anything you paste into the form is on the public internet at once.
The guides in this repository change only after review; the issue you open does not.

| What you have | Form | Direct link |
|---|---|---|
| You set something up on real equipment and it worked (or failed) | Verified field installation | [Open the field-report form](https://github.com/Router-Bypass-Project/router-bypass-field-guides/issues/new?template=verified-field-installation.md) |
| A guide is wrong about your hardware | Technical correction | [Open the correction form](https://github.com/Router-Bypass-Project/router-bypass-field-guides/issues/new?template=technical-correction.md) |
| You can identify a model, a revision, or tell two similar boxes apart | Equipment identification | [Open the identification form](https://github.com/Router-Bypass-Project/router-bypass-field-guides/issues/new?template=equipment-identification.md) |
| You have a workaround the guides do not cover | New workaround | [Open the workaround form](https://github.com/Router-Bypass-Project/router-bypass-field-guides/issues/new?template=new-workaround.md) |
| You want a device not covered yet | Equipment request | [Open the equipment-request form](https://github.com/Router-Bypass-Project/router-bypass-field-guides/issues/new?template=equipment-request.md) |
| You want to ask a question or discuss something first | Discussions | [Open Discussions](https://github.com/Router-Bypass-Project/router-bypass-field-guides/discussions) |

If those links ask you to sign in, sign in or create the free account, and GitHub returns you
to the form you clicked.

**What a good field report contains.** The exact model number from the label, the hardware
revision and firmware shown in the box's administration page, the date, the ISP and service
type, the steps in order, and what actually happened — including if it failed or surprised you.
The surprises are worth more than the successes. If a step did not behave the way the guide or
the manual said, that is the finding.

**One absolute rule, before anything else: never post credentials or identifiers.** No
passwords, Wi-Fi keys, MAC addresses, serial numbers, account numbers, public IP addresses,
street addresses, or photographs with any of those visible. If you are unsure, redact it.
See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full rule and why a leak cannot simply be
deleted afterwards.

**If you do know Git.** Corrections and new material can also arrive as a pull request; the
rules and the licensing declaration are in [`CONTRIBUTING.md`](CONTRIBUTING.md) and the
[PR template](https://github.com/Router-Bypass-Project/router-bypass-field-guides/blob/main/.github/PULL_REQUEST_TEMPLATE.md).
A single field report against any one of the remaining guides is still the most useful thing this
project could receive, and the field-report form is the shortest path to submitting one.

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
Firmware changes. Configurations differ. **Two procedures have been performed on real
installations** (FR-001, FR-002), but neither meets the Field-verified bar, and **most guides remain
untested.** Verify anything before relying on it, and keep a route back to the original
configuration. See [`LICENSE`](LICENSE) for the full disclaimer.
