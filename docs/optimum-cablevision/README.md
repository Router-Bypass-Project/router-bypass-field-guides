# Optimum / Cablevision

Field guides for Optimum and legacy Cablevision-supplied equipment.

**Status: sixteen guides published.** One guide carries a firsthand field experience;
the remainder are not field-verified. Every guide in this
directory states in its section 14 which manufacturer or ISP documents were inspected and
which were only named. Where nothing was opened the claims are Community-reported or
Unresolved rather than Manufacturer-confirmed.

Four guides carry Manufacturer-confirmed claims. Three rest on a document held and
hash recorded: the Altice Labs GR140DG manual (FG021, 4.2-2), the Optimum Gateway 5 install
sheet (FG023, COL0722OPT1322) and the Optimum Extender 6 install page (FG024). The fourth,
FG022 GR240BG 4.1-6, rests on a text extraction whose PDF download was blocked, so no
hash could be recorded; its section 14 and sources/README.md both say so, and a reviewer
should re-obtain the PDF before citing those figures. All such claims are hardware and
interface facts.

**One guide now describes a bridge-mode procedure that has worked in the field.**

`ubc1338.md` records a firsthand installer account of Optimum enabling bridge mode remotely
on a UBC1338 by telephone support. It is a single installation, not a repeatable proof, and
the gateway's own mode was never read from the device. Section 6.2 of that guide says so
plainly rather than presenting the install as measured. The rest of this directory still has
no confirmed bridge procedure, and neither fiber gateway manual contains a customer-facing
bridge setting at all.

**Cable modems and customer-owned modems**

- [`tm1602g.md`](tm1602g.md) - ARRIS TM1602G cable modem (v0.1.0, Preliminary).
  Legacy DOCSIS 3.0; eligibility rests on a policy page that has not been retrieved.
- [`tm3402.md`](tm3402.md) - ARRIS TM3402 DOCSIS 3.1 cable modem with two-line voice
  (v0.1.0, Preliminary). Named as the preferred Optimum voice modem, subject to
  eligibility. No Manufacturer-confirmed claim: the data sheet was not retrieved.
- [`customer-owned-docsis31.md`](customer-owned-docsis31.md) - customer-owned DOCSIS
  3.1 modems, ARRIS SURFboard S33 / S34 (v0.1.0, Preliminary). Internet-only accounts;
  no voice capability.

**Integrated gateways**

- [`tg1672g.md`](tg1672g.md) - ARRIS TG1672G DOCSIS 3.0 gateway (v0.1.0,
  Preliminary). Legacy; bridge mode reported at the generic ARRIS menu, unverified on
  the Optimum build.
- [`sagemcom-5260cv.md`](sagemcom-5260cv.md) - Sagemcom F@st 5260CV router
  (v0.1.0, Preliminary). Not a modem; removal, not bridging, is the bypass.
- [`ubc1319.md`](ubc1319.md) - Ubee UBC1319 DOCSIS 3.0 gateway (v0.1.0,
  Preliminary). Thin documentation; replacement preferred.
- [`ubc1322.md`](ubc1322.md) - Ubee UBC1322 DOCSIS 3.1 gateway (v0.1.0,
  Preliminary). AA variant has MoCA, BA does not; TV consequences unresolved.
- [`ubc1326.md`](ubc1326.md) - Ubee UBC1326 DOCSIS 3.1 gateway (v0.1.0,
  Preliminary). Thinnest documentation of the batch; bridge port unconfirmed.
- [`ubc1338.md`](ubc1338.md) - Ubee UBC1338 DOCSIS 3.1 gateway (v0.2.0,
  Preliminary). Remote bridge provisioning confirmed on one installation; hardware revision
  and firmware unknown. Voice-on-separate-eMTA and coax-fed TV topology.

**Fiber gateways**

- [`gr140dg.md`](gr140dg.md) - Altice Labs FiberGateway GR140DG GPON ONT and gateway
  (v0.1.0, Preliminary). Interfaces are Manufacturer-confirmed from the 4.2-2 manual;
  no bridge setting appears in it and every bypass step is unresolved.
- [`gr240bg.md`](gr240bg.md) - Altice Labs FiberGateway GR240BG GPON ONT and gateway
  (v0.1.0, Preliminary). Interfaces are Manufacturer-confirmed from the 4.1-6 manual;
  it has no WebGUI or user-configuration chapter (its Configuration chapter covers OLT
  activation and software download only), and the handoff port is a conflicting
  community claim.

**Television**

- [`legacy-cablevision-tv.md`](legacy-cablevision-tv.md) - Legacy Cablevision television
  equipment (FG019) (v0.1.0, Preliminary). Retired set-tops from Samsung and Scientific
  Atlanta. No document could be obtained, so the guide carries no Manufacturer-confirmed
  claim and no bypass procedure; it records what is known and what is not.

**Current Optimum gateways by marketing name**

- [`gateway-5.md`](gateway-5.md) - Optimum Gateway 5 (marketing designation) (v0.1.0,
  Preliminary). Not a model number. Optimum's install sheet (COL0722OPT1322, (c) 2022)
  labels an example unit Ubee UBC1322BA00 and documents coax, voice and three readiness
  lights. Bridge, port and TV behavior unresolved; use FG016 once the label confirms a
  UBC1322.
- [`gateway-6.md`](gateway-6.md) - Optimum Gateway 6, coax and fiber (v0.1.0,
  Preliminary). Optimum's extender page distinguishes six lights (Gateway 6) from ten
  lights (Fiber Gateway 6). Manufacturer and model not published in any retrieved source.
- [`gateway-6-max.md`](gateway-6-max.md) - Optimum Fiber Gateway 6 Max (v0.1.0,
  Preliminary). No Optimum document obtained. Multi-gigabit handoff and 10 GbE bridge are
  single community reports, not corroborated; treat the handoff port as an Optimum
  decision, not an assumption.

**Combined television and gateway**
- [`altice-one.md`](altice-one.md) - Altice One main unit and Mini (v0.1.0,
  Preliminary). No bridge mode is verified; treat every procedure step as untested.

This category includes legacy equipment still in service alongside current models. Note
the model and firmware explicitly in any contribution - behavior differs substantially
across generations.

Every technical claim carries one of five evidence classifications. See
[`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md).
