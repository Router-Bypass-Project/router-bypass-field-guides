# Verizon Fios

Field guides for Verizon Fios-supplied equipment.

**Status: eleven guides published.** None is field-verified: every guide's
`[Field-verified]` count is 0. Read each guide's section 13 before relying on any
claim.

- [`cr1000a.md`](cr1000a.md) — Verizon Fios Router CR1000A (v0.1.0, Preliminary).
  Internally consistent and review-corrected, but not field-verified. Read its section
  13 before relying on any claim, and section 6.2 before disabling DHCP on the router.
- [`cr1000b.md`](cr1000b.md) — Verizon Fios Router CR1000B (v0.2.0, Preliminary). Its
  interface table is confirmed against the CR1000B user guide, which was opened for this
  revision. Routing behavior, menu paths and firmware remain community-reported or unresolved;
  no field test exists.
- [`g3100.md`](g3100.md) — Verizon Fios Home Router G3100 (v0.1.0, Preliminary).
  The only guide in this directory that describes a legacy **coax WAN** handoff on the
  ISP router; read it before planning any coax-fed site.
- [`g1100.md`](g1100.md) — Verizon Quantum Gateway G1100 (v0.1.0, Preliminary). Menu
  paths are attributed to the user guide; outcomes are not established.
- [`mi424wr.md`](mi424wr.md) — Actiontec MI424WR (v0.1.0, Preliminary). **Revision
  differences matter and most revisions are undocumented**; read section 2 before
  touching a unit.
- [`westell-9100em.md`](westell-9100em.md) — Westell 9100EM (v0.1.0, Preliminary). The
  best-identified document in this set (030-300554 Rev. A, June 2008) and the oldest
  hardware; read section 2 before changing anything.
- [`tw-210x-a.md`](tw-210x-a.md) — Verizon Fios TW-210X-A ONT (v0.1.0, Preliminary).
  Direct ONT-to-router Ethernet; **no bridge mode involved**. Firsthand single
  installation; ONT revision and firmware unknown.
- [`legacy-tv.md`](legacy-tv.md) — Legacy Fios television equipment: Motorola QIP and Cisco
  CHS set-top families (FG007). **Retired equipment**: this guide documents migration, not a
  bypass, and has no per-model interface data. Read section 1 before inventorying.
- [`vms1100-ipc1100.md`](vms1100-ipc1100.md) — ARRIS VMS1100 / IPC1100, Fios Quantum TV
  (FG008). Proposed coax-plus-MoCA architecture; every procedure step is unverified. Its
  Manufacturer-confirmed claims are hardware specifications checked against the ARRIS VMS1100
  manual and the Verizon setup sheet, both of which were opened.
- [`vms4100-ipc4100.md`](vms4100-ipc4100.md) — ARRIS VMS4100 / IPC4100, Fios TV One (FG009).
  The simplest television case to field-test: wired Minis, one shared coax distribution. It
  carries **zero** Manufacturer-confirmed claims: no VMS4100 or IPC4100 document was opened.
- [`fios-tv-plus.md`](fios-tv-plus.md) — Fios TV+ (FG010). The most network-dependent Fios
  television product here. Setup facts come from Verizon's Fios TV+ setup instructions, opened
  for this revision; adapter compatibility and any topology change remain unresolved.

Each guide documents the ISP-side equipment's behavior and the constraints it imposes
— not a prescribed replacement vendor.

Every technical claim carries an evidence classification. See
[`VERIFICATION-STANDARDS.md`](../../VERIFICATION-STANDARDS.md). For the full plan
across both ISPs, see [`EQUIPMENT-INDEX.md`](../EQUIPMENT-INDEX.md).
