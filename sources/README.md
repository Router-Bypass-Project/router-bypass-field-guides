# Source provenance

Every document inspected for this repository is recorded here with its title, publisher,
printed revision or date, and a SHA-256 hash of the copy that was read. **The documents
themselves are not committed.** A hash plus the citation is the provenance: it lets a
reviewer obtain the same document and confirm it is the same file, without putting
third-party binaries in the repository.

There are **fifteen** documents in the table below. **This table is the CURRENT state, not the
v0.1 snapshot, and the two differ.** The v0.1 release's own copy of this file has 14 rows and
**no full 64-character SHA-256 at all** — 13 rows hold a 16-character prefix and 1 holds no hash
— so its release note's claim that 11 documents were "held and hashed" was both an
undercount (the table lists 14) and an overstatement (every hash was a 16-character prefix,
never a full value) when it was published (see the correction note under `[0.2.2]` in
`CHANGELOG.md`). Today's table, re-checked for the
current revision, is 15 rows: **thirteen carry a full SHA-256, GR140DG carries a 16-character
prefix only, and one — the Altice Labs GR240BG manual — was read as text only and is held without
any hash.** The row count and the hash coverage differ between the two, and neither figure should
be read back onto the other. A prefix is not a full value and cannot be reconstructed; a document
with no hash cannot be re-verified against a binary at all.
Some of these documents cover
more than one piece of equipment; the Verizon *ADD/REPAIR VMS 1100 & Media Client* sheet, for
example, is the source for both the VMS1100 and the IPC1100. Count documents, not devices.

Each guide's section 14 names which of these documents it relied on, quotes the passage,
and states which of its citations were only identified and not opened.

| Document | Publisher | Revision / date | SHA-256 | Source link | Re-checked for this revision |
|---|---|---|---|---|---|
| Fios Quantum Gateway User Guide, Model Fios-G1100 | Verizon | ©2019; no revision printed | `12ee7765299ffc304f4483a3f4c4d1c8b3a0b98d34f5fbc76c84a61ee323d74f` | [PDF](https://www.verizon.com/about/sites/default/files/fqgrouter-userguide.pdf) | 12,643,387 bytes; hash matches prefix |
| Fios Router User Guide, Model G3100 | Verizon | ©2021; no revision printed | `aeb7c11b6390158627aa7ce3d0302b106d1946a7de4de06e7bed09fe40edf409` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/internet/fios-router-user-guide.pdf) | 7,149,510 bytes; hash matches prefix |
| Verizon Router User Guide, Model CR1000A | Verizon | ©2025; no revision printed | `f19958e63d9e259d36de6bc228039c4d6f99083bcbdb4f0fe9295c928941c3c9` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/internet/verizon-router-guide.pdf) | 7,204,281 bytes; hash matches prefix |
| Verizon Router User Guide, Model CR1000B | Verizon | ©2022; no revision printed | `49b80ffd88082c0c111aa89227de48acbedb73b205fa2b95cabef9d3308a21fa` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/internet/verizon-cr1000b-router-guide.pdf) | 7,757,536 bytes; hash matches prefix |
| Wireless Broadband Router MI424WR rev. I User Manual | Verizon | no revision printed | `9e2ccfcc58a385853c8b6a6d9181167c2ba3e14add83719461f47487329eaacb` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/vz_bhr3_rev_i_user_manual.pdf) | 13,523,468 bytes; hash matches prefix |
| Verizon FiOS Router (Model 9100EM) User Guide | Verizon | 030-300554 Rev. A, June 2008 | `e29d02b9b85d165d744cd516358bf52a4324f7286cd60bf891a8f7f454124a5c` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/vz9100em_user_guide-upd.pdf) | 11,769,216 bytes; hash matches prefix |
| ADD/REPAIR VMS 1100 & Media Client setup instructions | Verizon | form 11260946, 09-23 | `bd7c1a55c0c9a4930902d7e44451ce7420028fa345d990bb68dd926b89bd3711` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/fios-tv-vms-1100-and-media-client-install-guide.pdf) | 627,970 bytes; hash matches prefix |
| Fios TV+ setup instructions | Verizon | © 2024 Verizon, form 01-24 | `f07351d977d94bc95fb9a32a313281126806db80066de765ce286413051071d2` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/verizon-fios-tv-plus-setup-instructions.pdf) | 955,800 bytes; hash matches prefix |
| VMS1100 Hybrid QAM/IP Video Media Server Installation and Operation Manual | ARRIS | 365-095-25654 x.1 | `a7ed9915947a20a1358e9f9915ae1b560a9241b2a639c6f2877ad17e3b02049b` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/vms1100_install_ops_manual-s.pdf) | 4,193,560 bytes; hash matches prefix |
| QIP7000 (P2) Series Hybrid QAM/IP HD Set-top Terminal Installation Manual | Motorola | 574702-001 a | `c9deb0730180295e00584feca277cf6e775910d692ccebb01c348202ce42a8d4` | [PDF](https://www.verizon.com/content/dam/verizon/support/consumer/documents/motorola_7232p2_use_4160.pdf) | 3,656,863 bytes; hash matches prefix |
| Touchstone DOCSIS 3.0 Upgradeable 16x4 Telephony Modem TM1602 datasheet | ARRIS | product code 1000179, v2 | `69887f9a0d598a3a6f92349fd1b7b60db4b4de259d2f4969dba40c24b04f3dab` | [PDF](https://d15yx0mnc9teae.cloudfront.net/sites/default/files/tm1602_datasheet-v2.pdf) | 528,503 bytes; hash matches prefix |
| Replacing an Altice One Mini | Optimum | COL420OPTMINISWAP; no revision printed | `db6221ce26ecddefa2d5e97e27e90c276a7eddd63ba739ba3a18533b97abc7c8` | [PDF](https://www.optimum.net/cdn/static.tvlistings.optimum.net/ool/static/prod/documents/user-guides/Replacing_an_Altice_One_Mini_Guide.pdf) | 624,185 bytes; hash matches prefix |
| User Manual – FGW GR140DG Wi-Fi 6 | Altice Labs, S.A. | Document version 4.2-2, 2020-10; 101 pages | `5d861d68f827acce` (prefix only — full value not re-obtained) | not verified — see below | — |
| FiberGateway User Manual GR240BG | Altice Labs, S.A. | Document Version 4.1-6, 2018-01; 56 pages; text extraction only, no PDF held | none — see note | not verified — see below | — |
| Optimum "Gateway 5" installation instructions (install or replace a Gateway 5) | CSC Holdings, LLC (Optimum) | document code COL0722OPT1322; © 2022 | `78f6d8a6ac9aef94f05a2b62ef361ae7bf33cda0899b0ff3f1db9769091a3b35` | [PDF](https://www.optimum.net/cdn/static.tvlistings.optimum.net/ool/static/prod/documents/user-guides/Gateway_5_Install_Guide.pdf) | 536,307 bytes, two pages; hash matches prefix |

Links are courtesy pointers, not provenance: the hash is what a reviewer verifies against.
Every link above was downloaded again during this revision and its SHA-256 compared with the
recorded value; each one matched. A link that stops resolving is not a reason to edit a hash.

## Named but not opened

These documents are cited by a guide but were never opened, so they are not in the table
above and carry no hash. Each guide's section 14 says which of its citations are in this
state.

- Cisco and Motorola migration FAQ (Verizon), retired-equipment list (Verizon)
- Verizon legacy MI424WR manual; C/D/F family manual (third-party mirror)
- Optimum Altice One guide; Optimum TV Box self-install guide
- Optimum customer-owned modem policy page; ARRIS TM1602G user guide
- Fios TV Home app FAQs (Verizon)
- Optimum Samsung / Scientific Atlanta self-install guide; Optimum equipment lineup guidance;
  Optimum equipment return policy; Optimum service troubleshooting guidance; Optimum app
  requirements — all named in FG019 and none opened. FG019 therefore carries no
  Manufacturer-confirmed claim.
- **GR240BG manual PDF.** The GR240BG manual's text was obtained and read, but no hash
  can be recorded: the hosting page served the manual as text while the binary download was
  blocked, so no PDF was held. Its provenance therefore rests on the FCC
  filing metadata (FCC ID 2ACJF-FGW-GR240BG, document ID 3734154, type "Users Manual",
  document version 4.1-6 / 2018-01). A reviewer who wants a hash must re-obtain the PDF.
- **VMS4100 / IPC4100 manuals.** No VMS4100 manual was obtained. The IPC4100 guide was
  requested but the host returned an error page, not a PDF; nothing was read. `vms4100-ipc4100.md`
  therefore carries zero Manufacturer-confirmed claims.

All other Verizon community references, and the Fios router guides within this repository,
are likewise not manufacturer documents.

## Hash method

A full SHA-256 is 64 hexadecimal characters. It is computed with `shasum -a 256 <file>` on the
exact PDF that was read; a hash of extracted text, or of a re-rendered or re-saved copy, is a
different document and must not be recorded here. Where only a 16-character prefix exists, no
full value was kept and none can be reconstructed from the prefix — obtain the document again,
confirm the new digest begins with the recorded characters, and replace the row. If it does
not, the document has changed: add a new row rather than overwriting the old one.

## Record format for a new source

| Field | |
|---|---|
| Document title | |
| Publisher | |
| Revision or date as printed | |
| SHA-256 of the copy read | |
| Source link (only if re-checked and it resolves to the document) | |
| Guide and section that cite it | |
