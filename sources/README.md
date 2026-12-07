# Source provenance

Every document inspected for this repository is recorded here with its title, publisher,
printed revision or date, and a SHA-256 hash of the copy that was read. **The documents
themselves are not committed.** A hash plus the citation is the provenance: it lets a
reviewer obtain the same document and confirm it is the same file, without putting
third-party binaries in the repository.

Each guide's section 14 names which of these documents it relied on, quotes the passage,
and states which of its citations were only identified and not opened.

| Document | Publisher | Revision / date | SHA-256 (first 16) |
|---|---|---|---|
| Fios Quantum Gateway User Guide, Model Fios-G1100 | Verizon | ©2019; no revision printed | 12ee7765299ffc30 |
| Fios Router User Guide, Model G3100 | Verizon | ©2021; no revision printed | aeb7c11b63901586 |
| Verizon Router User Guide, Model CR1000A | Verizon | ©2025; no revision printed | f19958e63d9e259d |
| Verizon Router User Guide, Model CR1000B | Verizon | ©2022; no revision printed | 49b80ffd88082c0c |
| Wireless Broadband Router MI424WR rev. I User Manual | Verizon | no revision printed | 9e2ccfcc58a38585 |
| Verizon FiOS Router (Model 9100EM) User Guide | Verizon | 030-300554 Rev. A, June 2008 | e29d02b9b85d165d |
| ADD/REPAIR VMS 1100 & Media Client setup instructions | Verizon | form 11260946, 09-23 | bd7c1a55c0c9a493 |
| Fios TV+ setup instructions | Verizon | © 2024 Verizon, form 01-24 | f07351d977d94bc9 |
| VMS1100 Hybrid QAM/IP Video Media Server Installation and Operation Manual | ARRIS | 365-095-25654 x.1 | a7ed9915947a20a1 |
| QIP7000 (P2) Series Hybrid QAM/IP HD Set-top Terminal Installation Manual | Motorola | 574702-001 a | c9deb0730180295e |
| Touchstone DOCSIS 3.0 Upgradeable 16x4 Telephony Modem TM1602 datasheet | ARRIS | product code 1000179, v2 | 69887f9a0d598a3a |
| Replacing an Altice One Mini | Optimum | COL420OPTMINISWAP; no revision printed | db6221ce26ecddef |
| User Manual – FGW GR140DG Wi-Fi 6 | Altice Labs, S.A. | Document version 4.2-2, 2020-10; 101 pages | 5d861d68f827acce |
| FiberGateway User Manual GR240BG | Altice Labs, S.A. | Document Version 4.1-6, 2018-01; 56 pages; text extraction only, no PDF held | none — see note |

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

## Record format for a new source

| Field | |
|---|---|
| Document title | |
| Publisher | |
| Revision or date as printed | |
| SHA-256 of the copy read | |
| Guide and section that cite it | |
