# Contributing

Thanks for considering a contribution. This project is only as good as the field observations people bring to it.

**Scope:** Verizon Fios and Optimum (formerly Cablevision) residential services, with emphasis on equipment and services deployed throughout Long Island, New York. See `README.md`.

---

## Before you start

**Read [`VERIFICATION-STANDARDS.md`](VERIFICATION-STANDARDS.md).** Every technical claim needs an evidence classification. A pull request containing unclassified claims will be sent back.

**Read [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).** It is short and it is enforced.

---

## The one absolute rule

**Never submit credentials, identifiers, addresses, or identifying photographs.**

This includes passwords, Wi-Fi keys, MAC addresses, serial numbers, account numbers, public IPs, street addresses, and SSIDs that identify a person or place.

If you are unsure whether something is sensitive, it is. Redact it.

A single leak is permanent — it lives in the git history even after you delete the file. If you have already pushed a secret, say so immediately rather than trying to bury it; the repository history will need rewriting and that is a maintainer task.

---

## What we want

### Field reports

The most valuable contribution. Use the [Verified field installation](.github/ISSUE_TEMPLATE/verified-field-installation.md) template.

Record: exact model, hardware revision, firmware version, date, ISP and service type, what you did, what happened.

The *surprises* are worth more than the successes. If something did not work the way the manual said, that is the finding.

**Incomplete reports are explicitly wanted.** If you do not have the hardware revision, the
firmware version, or every step written down, submit the report anyway. A report missing one or
two fields is still primary evidence and is more useful than silence. An incomplete report is
**eligible** for publication at the `[Community-reported]` level, with the gaps stated in the
report, following maintainer review — it is not guaranteed publication, since a report can still
be declined for reasons unrelated to completeness (identifying detail that cannot be sanitized,
no usable observation, or a duplicate of an existing report). Omission of a required field keeps
a report below Field-verified; it does not by itself disqualify it. See
`VERIFICATION-STANDARDS.md` §4.

### Technical corrections

If a guide is wrong, say so. Use the [Technical correction](.github/ISSUE_TEMPLATE/technical-correction.md) template. Corrections are treated as first-class contributions, not as complaints.

Include: what the guide says, what you observed, and the hardware/firmware context.

We would rather be corrected than be confident and wrong.

### Equipment identification

Firmware behavior varies by hardware revision, and model numbers are frequently reused. If you can identify a revision or distinguish two similar models, that is genuinely useful. Use the [Equipment identification](.github/ISSUE_TEMPLATE/equipment-identification.md) template.

### Workarounds

New or improved workarounds, especially where the current documentation says "unresolved". Use the [New workaround](.github/ISSUE_TEMPLATE/new-workaround.md) template.

### Equipment requests

Requesting coverage for a device is welcome — use the [Equipment request](.github/ISSUE_TEMPLATE/equipment-request.md) template. State whether you can test it. A request without someone able to verify it is recorded as an open gap, not as a guide.

**This project’s ISP scope is Verizon Fios and Optimum only.**

**Scope expansion is exclusively a maintainer decision.** Contributors do not
initiate it, and a pull request adding another ISP will be closed. If you believe
another ISP belongs in scope, raise it in Discussions for the maintainers to
consider — but do not begin work expecting it to be accepted.

## Pull requests

1. Fork, branch from `main`.
2. One logical change per PR.
3. State the evidence classification for every technical claim you add or change.
4. Complete the **contributor licensing and ownership declaration** in the PR template.
5. Update `CHANGELOG.md` for anything a reader would notice.
6. Fill in the sanitization checklist.

Small PRs get reviewed faster. A 400-line guide rewrite with no context will sit.

---

## Style

- Plain English. Short sentences.
- Describe **observed behavior**, not what should happen.
- Qualify claims with hardware and firmware.
- Prefer tables over prose for port layouts, LED states, and decision matrices.
- Do not editorialise about an ISP's competence. Describe the constraint; leave the opinion out.

---

## Images

**Third-party photographs are excluded from the initial release** for licensing reasons — see [`LICENSING.md`](LICENSING.md).

**Original photographs** you have taken and are willing to license under CC BY 4.0 are welcome, subject to:

- Confirming you are the photographer and rights holder
- Redacting **every** identifier on equipment labels before committing
- Preferring PNG or JPEG, unmodified. Do not upscale.

If an image's license is unclear, do not submit it. We can proceed without a photograph; we cannot proceed after a license violation.

---

## Review

Maintainers will check:

- Evidence classification present and appropriate
- No credentials or identifying information
- Hardware and firmware stated
- Claim strength matches evidence
- Licensing declaration completed
- `CHANGELOG.md` updated

Expect questions. Being asked "what firmware?" is not hostility — it is the difference between a field guide and an anecdote.

---

## License of contributions

Original documentation in this project is licensed **CC BY 4.0**. By submitting a contribution you agree it may be published under that license, and you grant the project a perpetual, non-exclusive, royalty-free license to publish and adapt it. **You retain copyright** to your contribution.

If you are contributing on behalf of an employer, confirm you have the right to do so before opening the PR.
