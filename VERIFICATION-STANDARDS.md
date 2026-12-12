# Verification Standards

Every technical claim in this repository carries an evidence classification. This file defines them, states what evidence each requires, and explains how to change a classification.

A claim without a classification is a defect and will be flagged in review.

**Scope of these standards:** Verizon Fios and Optimum (formerly Cablevision) residential services, with particular emphasis on equipment and services deployed throughout Long Island, New York. See `README.md` for the project's geographic scope.

---

## 1–5. The five classifications

`§1` and `§2` … `§5` below refer to the classification numbers, which these standards
number the same way (1 Manufacturer-confirmed through 5 Unresolved). The later
procedural sections are numbered from 6 so that a citation to `§4` always means a
classification and never an unrelated section.

### 1. Manufacturer-confirmed

**Definition:** The claim is stated in official documentation published by the equipment manufacturer or the ISP **that the author of the guide actually opened and read**.

**Requires all of:**
- An identifiable official document — a title, a document number where one exists, and a
  date or revision where the document prints one
- Evidence that the document was **inspected**: the guide states in section 14 what was
  read, and quotes or paraphrases the relevant passage
- A note on what exactly it says (manufacturers are often vague; quote the relevant passage)

**A bibliography row is not a source.** Naming a document, giving its title, or recording
a page reference from secondary research does not make a claim Manufacturer-confirmed.
"Identified during prior research" is not inspection. If the document was not opened, the
claim cannot wear this marker, whether it is a hardware fact or a behavior.

**There is no qualified form of this marker.** The former
`[Manufacturer-confirmed (unretrieved)]` classification has been abolished. There are
exactly five classifications and no others. Retrieval status is not a classification:
each guide states in its section 14 prose which sources were inspected, which were only
identified, and which carry no revision or date.

**Hardware versus behavior.** A hardware specification (port count, form factor,
manufacturer, radio standard, DOCSIS class) can normally be confirmed from a datasheet or
user guide once one is opened. A behavior, procedure, policy or firmware claim depends on
configuration and revision, so even an opened document often supports only
`[Community-reported]`, and an unverified procedure is `[Unresolved]`. Do not preserve a
classification because it was already there.

**Caveats:**
- Documentation frequently lags firmware. "Manufacturer-confirmed" describes the *document*, not necessarily current behavior.
- Marketing copy is not technical documentation. Do not cite a product page for a technical claim.

---

### 2. Field-verified

**Definition:** A contributor reproduced the behavior on the named hardware and
documented it to the standard below.

**Who may submit field verification:** technicians, systems integrators, network
professionals, and experienced homeowners. **Credentials are not required.** The
standard is the evidence, not the job title. A homeowner who documents model,
revision, firmware, date and reproducible steps meets the bar; a credentialed
technician who writes "I tried it and it worked" does not.

**Requires ALL of:**

| Field | Why |
|---|---|
| Exact model | Similar model numbers are not interchangeable |
| Hardware revision | Behavior changes between revisions |
| Firmware version | The most common source of divergence |
| Date verified | Behavior changes over time |
| ISP and service type | Fios and Optimum configurations differ |
| Steps performed | Enough for another person to repeat it |
| Observed result | What actually happened, not what should have |

**Caveats:**
- One successful attempt is weak evidence. Note whether it was repeated.
- "I have seen this work" without steps is not field verification — it is community-reported.
- Verification on a service configuration outside Long Island is valid, but state the configuration explicitly so readers can judge whether it transfers.

---

### 3. Independently corroborated

**Definition:** Two or more unconnected reporters describe the same behavior on comparable hardware.

**Requires:**
- At least two sources
- The sources must be *unconnected* — two posts by the same person, or two people who worked the same job, count as one
- Notes on where each source differs as well as where they agree

**Caveats:**
- Agreement does not prove correctness. Two people can independently repeat the same misreading of a manual.
- Corroboration on different firmware versions is weaker than on the same version.

---

### 4. Community-reported

**Definition:** A single credible report, not yet reproduced or independently corroborated.

**Requires:**
- A link or reference to the report
- Hardware and firmware if stated
- An explicit note that it is unverified

**Use it for:** surfacing a plausible behavior worth checking, and for recording observations that would otherwise be lost.

**Firsthand but incomplete evidence publishes here.** A contributor who performed a procedure
themselves, but did not record every field required by section 2 (typically hardware revision or
firmware version), is reporting primary evidence that falls short of Field-verified. It is
published under this classification, and the report should say which fields are missing. Omission
of a required field keeps evidence out of Field-verified; it does not make the report
second-hand.

**Do not use it for:** anything a reader might follow as a procedure without reading carefully.

---

### 5. Unresolved

**Definition:** A known open question. Something that is **not** established, not understood, or that multiple people disagree about.

**Requires:**
- A clear statement of the question
- What has been tried
- Why it remains open

**Unresolved entries are the most valuable content in the repository.** They tell the next person where the work is, and they prevent a guess from hardening into received wisdom.

**Unresolved is not a weaker field-verified.** It is a different thing entirely: it is an honest statement that we do not know.

---

## 6. Different classifications can coexist for the same claim

A single technical behavior may simultaneously have manufacturer documentation and
field evidence. **Both are recorded. Neither cancels the other.**

For example, on one device:

| Source | Claim |
|---|---|
| Manufacturer documentation | Bridge mode is supported |
| Field observation | Bridge mode is present but reverts after reboot on firmware 3.2.1 |

Both are true statements about different things, and both belong in the guide.

### How to document a discrepancy

When documentation and field evidence disagree, or two field reports disagree:

1. Record **both** claims with their own classification, side by side.
2. Add an explicit **Discrepancy** note stating what differs and the conditions
   (firmware version, hardware revision, service configuration) under which each was
   observed.
3. Do **not** silently prefer one. Do not downgrade a manufacturer statement because
   one field report contradicts it, and do not discard a field report because
   documentation says otherwise.
4. If the disagreement cannot be resolved and both are credible, the summary
   classification for that specific behavior becomes **Unresolved**, with the
   disagreement retained underneath.

### Do not force a single classification

Collapsing a documented claim and a contradicting field observation into one label
destroys information. A reader needs to know *that* the manual and reality differ —
that is often the most useful sentence in the guide.

---


---

## 7. Which classification to use

```
Is it in official documentation?
  YES -> Manufacturer-confirmed
  NO  -> Did you reproduce it yourself?
          YES -> Did you record every field the section 2 table requires
                 (including revision and firmware)?
                 YES -> Field-verified
                 NO  -> Community-reported (firsthand, incomplete)
          NO  -> Do two unconnected sources agree?
                  YES -> Independently corroborated
                  NO  -> Is it a single credible report?
                          YES -> Community-reported
                          NO  -> Unresolved
```

When in doubt, **choose the weaker classification.** Overstating confidence is the single most damaging thing you can do to a field guide.

---

## 8. Moving between classifications

| From | To | Requirement |
|---|---|---|
| Community-reported | Independently corroborated | A second unconnected source |
| Community-reported | Field-verified | Your own documented reproduction |
| Independently corroborated | Field-verified | Your own documented reproduction |
| Field-verified | — | Field-verified is the practical ceiling for behavior claims |
| Any | Unresolved | Evidence was contradicted or withdrawn |

**Classifications can move down, not just up.** If a firmware update changes behavior, an entry marked field-verified must be downgraded or annotated with the version boundary. It is not acceptable to leave a stale claim at high confidence.

---

## 9. Downgrading on contradiction

If your evidence contradicts an existing entry:

1. Do **not** silently overwrite it.
2. Open a **Technical correction** issue.
3. Record both observations, with the hardware, firmware and date for each.
4. If both are credible and they disagree, the honest classification is **Unresolved**, with the disagreement documented.

Two technicians disagreeing is information, not a problem to be smoothed over.

---

## 10. Wording conventions

**Use:**

- "On <model> running firmware <version>, the observed behavior was..."
- "Not verified on <other model>."
- "Reported by two contributors; not reproduced by the maintainers."
- "Unresolved: no consistent account across three reports."

**Avoid:**

- "The router supports..." (which router, which firmware?)
- "This works." (on what?)
- "Always" / "never" (unless manufacturer-confirmed, and even then, note the version)
- "According to a forum post..." (link it, date it, and classify it)

---

## 11. Credential and privacy standard

Non-negotiable. Applies to every contribution.

**Never publish:**

- Passwords, default or otherwise
- Wi-Fi keys
- Account numbers, subscriber IDs, or billing identifiers
- MAC addresses, serial numbers, or other device-unique identifiers
- Public IP addresses or precise geographic locations
- Street addresses or any photograph showing one
- SSIDs that identify a person, business, or location
- Configuration exports containing any of the above

**Photographs must be sanitized before inclusion.** This covers both what is
visible and what is embedded in the file.

**Visible content to redact:**

- Serial numbers
- MAC addresses
- Wi-Fi passwords or default keys
- Account or subscriber numbers
- Any printed address or location text

**Embedded metadata to strip — every time:**

| Metadata | Why it matters |
|---|---|
| **EXIF data** | Camera model, device serial, capture timestamp, editing history |
| **GPS coordinates** | Reveals where the photograph was taken. The most dangerous of all — one unstripped GPS tag can disclose a home or client address |
| **QR codes** | Often encode Wi-Fi credentials, setup URLs, or device identifiers. Do not assume a QR code is harmless because it looks generic |
| **Equipment barcodes** | Usually encode the serial number or MAC that was redacted from the printed label. Redacting the text and leaving the barcode exposes the same value |
| Identifiers in file names | File names persist in git history even if the image is later replaced |

**Barcodes and QR codes are identifiers.** Redacting a printed label while leaving a
scannable barcode beside it achieves nothing. Cover both.

**Verify before committing:**

```
exiftool <image>          # inspect everything embedded
magick <image> -strip     # remove all metadata
```

Re-run `exiftool` afterward and confirm no GPS, serial, or timestamp fields remain.
Never assume an image is clean because you edited it in a tool — many editors
preserve EXIF by default.

**No third-party photographs are included in the initial release** — see [`LICENSING.md`](LICENSING.md) for the licensing reason. The redaction standard still applies to any original photography added.

When in doubt, redact. A redacted image is useful; a leak is permanent.

---

## 12. Scope statement for contributors

This project documents Verizon Fios and Optimum residential services, with emphasis on Long Island deployments. A contribution from another region is acceptable where the same equipment and service profile applies — but state the location and service configuration so a reader can judge whether the behavior transfers.

Do not extend the project's stated scope by implication. If you are documenting a different ISP, that requires a separate decision, not a pull request.
