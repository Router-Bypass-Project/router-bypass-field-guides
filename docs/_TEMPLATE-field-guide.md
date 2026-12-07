# Field Guide Template — [Manufacturer] [Model]

<!--
Reusable template for ISP Router Bypass Field Guides.
Copy this file into the appropriate docs/ subdirectory and rename it after the model
(e.g. docs/verizon-fios/example-model.md). Delete this comment block in the copy.

Required reading before filling this in:
  - VERIFICATION-STANDARDS.md (defines the five evidence classifications and the
    coexisting-classification rule)
  - CONTRIBUTING.md (style, sanitization, and review expectations)

Rules for every claim in this template:
  1. Every technical claim carries exactly one of the five classification markers
     defined below. A claim without a marker is a defect.
  2. Do not invent. If the source material does not state something, mark it
     Unresolved and describe the open question.
  3. Do not promote preliminary research to Field-verified. Field-verified requires
     all seven fields listed in VERIFICATION-STANDARDS.md (model, hardware revision,
     firmware, date, ISP/service type, steps, observed result).
  4. Documentation and field evidence may disagree. Record both. Do not collapse
     them into one label — see "Coexisting classifications" below.
  5. Strip every credential and identifier before committing. See the credential
     and privacy standard in VERIFICATION-STANDARDS.md.
-->

**Equipment:** [Manufacturer] [Model]
**Service:** [Verizon Fios | Optimum]
**Guide version:** 0.1.0
**Last updated:** [YYYY-MM-DD]

## Summary

[Two to four sentences: what this device is, what it does in a residential
installation, and whether a bypass is possible, conditional, or not advisable.

One sentence stating the strongest classification in this guide and one stating
what remains Unresolved. Do not overstate.]

---

## Evidence classification markers

Every claim in this guide ends with one of the following five markers. They are
defined in [`VERIFICATION-STANDARDS.md`](../VERIFICATION-STANDARDS.md).

Marker density rule: put a marker on the smallest unit that carries a fact — a table
cell, a bullet, or a clause stating its own fact. A marker on a parent bullet does
not cover a sub-bullet, a table row, or a continuation line. If a number of bullets
share one marker, ask whether you are hiding an unclassified claim; usually you are.

| Marker | Meaning | Source required |
|---|---|---|
| `[Manufacturer-confirmed]` | Stated in official manufacturer or ISP documentation | Document title, revision/date, quoted passage |
| `[Field-verified]` | Reproduced by a contributor and documented to the full standard | Model, hardware revision, firmware, date, ISP/service type, steps, observed result |
| `[Independently corroborated]` | Two or more unconnected reporters describe the same behavior | Both sources, notes on agreement and difference |
| `[Community-reported]` | A single credible report, not yet reproduced | Report reference, hardware and firmware if stated, explicit unverified note |
| `[Unresolved]` | Known open question — explicitly **not** a procedure | The question, what has been tried, why it remains open |

When in doubt, choose the weaker classification.

### Coexisting classifications

A claim may carry more than one marker when different evidence types support
different parts of it. Place both markers on the claim and state which evidence
supports which part. Example:

> Bridge mode is present in the administrative interface `[Manufacturer-confirmed]`,
> but one contributor reports that it reverts to routed mode after a power cycle on
> a specific firmware version `[Community-reported]`.

When documentation and field evidence conflict and the conflict cannot be
resolved, the summary classification for that specific behavior becomes
`[Unresolved]` and both supporting observations are recorded underneath. See
"Different classifications can coexist for the same claim" in
`VERIFICATION-STANDARDS.md`.

---

## 1. Equipment identification

[What the device is, what role it plays in a residential installation, and how to
identify it physically. Describe the label, the ports, the indicator LEDs, and any
model-number variants that are easily confused.]

| Item | Detail | Classification |
|---|---|---|
| Manufacturer | | |
| Model | | |
| Device class | [ONT / modem / gateway / router / set-top box] | |
| Distinguishing variants | | |

**Identification cautions.** [Note any near-identical models, suffix differences, or
labeling traps that cause a wrong part to be installed.]

---

## 2. Hardware revisions

[Record every hardware revision the source material distinguishes. Behavior and
port layout change between revisions. If revision information is not available,
state that explicitly rather than omitting the section.]

| Revision | Distinguishing features | Notes | Classification |
|---|---|---|---|
| | | | |

---

## 3. Firmware considerations

[Firmware is the most common source of divergent behavior. Note known firmware
families, menu paths that differ between versions, and anything the source
describes as version-dependent. Where the source does not state a version, say so.]

- [Claim] `[classification]`
- Menu path (if documented): `[Manufacturer-confirmed]`

---

## 4. ISP service compatibility

[Which ISP services are supported, which are conditional, and which are not.
Cover internet, television, and telephone separately if the device touches them.]

| Service | Compatibility | Classification |
|---|---|---|
| Internet | | |
| Television | | |
| Telephone | | |

---

## 5. Supported network topologies

[Describe each topology the source documents, from most to least preferred. Use
tables or fenced diagrams. Do not prescribe a replacement vendor — write "the
replacement router", "the third-party router", or "your router's WAN port".]

**Topology A — [name]**

```
[ISP demarcation] → [equipment] → Ethernet → [replacement router WAN] → LAN
```

[Explain what must remain in place for this topology to work and what the source
states about it. `[classification]`]

---

## 6. Bridge mode and router bypass procedures

[Step-by-step, numbered. Each step states what to record, what to change, and what
to observe. If the source does not establish that a true bridge mode exists, say so
in the first paragraph — do not describe a procedure as a bridge when it is a
LAN-to-LAN conversion or a double NAT.]

**Prerequisites.** [What must be recorded or confirmed before starting.]

**Procedure.**

Rule, per VERIFICATION-STANDARDS.md section 4: a multi-step procedure that has not
been performed and recorded is `[Unresolved]`, **not** `[Community-reported]` — a
reader follows a procedure, and an untested sequence is not evidence that it works.
If the source called the sequence "proposed", say so in a scope note above the steps.
`[Community-reported]` is acceptable on a step only where you can cite a specific
report that this step worked, and then the citation must appear in section 14.

**Marker placement on numbered steps is not optional.** Put the marker at the end of
each numbered step, on its own final line, indented three spaces to match the step
text. A reader scanning the step list must see every step's classification without
reading the wrapped continuation lines:

```
3. Disable IPv4 DHCP. The menu path is reported; persistence is not.
   `[Unresolved]`
```

Do not bury the marker mid-paragraph on a continuation line, and do not put a marker
only on the first step and assume it covers the rest. A step with no marker of its own
is a defect. If a step carries two evidence bases, put both on the final line:
`[Community-reported]` `[Unresolved]`.

1. [Step: what to do, and the short reason.]
   `[Unresolved]` — [what is untested]
2. [Step, with any step-specific caveat in the same paragraph.]
   `[classification]` — [why this one differs]

**Preserve these warnings from the source, in substance:**

> [Each warning the source carries, e.g. factory-reset cautions, inbound port
> forward cautions, cautions against disabling radios before dependencies are known.]

---

## 7. WAN configuration requirements

[What the replacement router's WAN interface needs: address method, MTU, VLAN
tagging, PPPoE, MAC cloning policy. State "not required" explicitly where the
source says it is not needed.]

| Setting | Requirement | Classification |
|---|---|---|
| Addressing | | |
| MTU | | |
| WAN VLAN tagging | | |
| PPPoE | | |
| MAC cloning | | |
| IPv6 | | |

---

## 8. Television and telephone dependencies

[Set-top boxes, Mini/client endpoints, media servers, MoCA distribution, voice
lines, battery backup. Name every model the source names. Record where TV or voice
depends on the ISP router's presence.]

---

## 9. Installation verification

[Checkbox acceptance list. Every item must be testable and observable.

For any procedure with a documented failure mode — a setting that may not persist, a
reboot that may revert, a link that may renegotiate — add an acceptance item that
would actually DETECT it, and put a stop condition in the procedure itself. An
acceptance list that cannot fail is not an acceptance list.]

- [ ] [Item]
- [ ] [Persistence check: setting X still in place after reboot / power cycle]

---

## 10. Rollback procedures

[Exact reversal steps, in order. Include what to restore, who to contact, and how
to confirm the original service is back. Note any case where rollback is not
guaranteed.

If the main procedure disables a management path — DHCP, a radio, a management VLAN,
an upstream route — rollback MUST include explicit re-enable steps, and the main
procedure MUST require recording the management address, address pool, and whether
that address is DHCP-assigned BEFORE the disable step. If the recovery path is not
known, say so as `[Unresolved]` and mark the disable step accordingly. Do not present
an unrecoverable step as routine.]

---

## 11. Known limitations

[Constraints that remain after a successful bypass. Be specific about function that
is reduced or unavailable.

Every limitation gets its own marker, including sub-bullets and explanatory clauses
that state a separate fact. A parent bullet's marker does not cover its children.]

- [Limitation] `[classification]`
  - [Sub-claim carrying its own fact] `[classification]`

---

## 12. Unresolved questions

[These are the most valuable part of the guide. Each entry states the question,
what has been tried, and why it is still open.]

- **Q:** [Question]
  - Tried: [what was attempted or what evidence exists]
  - Open because: [why it is not settled] `[Unresolved]`

---

## 13. Evidence classifications

[Summary distribution for this guide. Update whenever claims are added or
reclassified.

Counting rule: these are literal marker counts in this file, not topic counts. List
which section and which claims sit in each bucket so a reader can verify. If a claim
carries two markers, say so and count it in both. Regenerate with:

    for m in Manufacturer-confirmed Community-reported Field-verified \
             Independently-corroborated Unresolved; do
      printf '%-28s %s\n' "$m" "$(grep -o "\[$m\]" <this-file> | wc -l)"
    done

Do not hand-adjust these numbers. If you quote marker names in prose elsewhere in
the file, note that whole-file grep will over-count by that much.]

| Classification | Count (markers) | Applies to (section and claim) |
|---|---|---|
| Manufacturer-confirmed | | |
| Field-verified | | |
| Independently corroborated | | |
| Community-reported | | |
| Unresolved | | |

---

## 14. Source citations

[One entry per source, with the field set used in `sources/README.md`. Do not
fabricate URLs. If a source is not publicly linkable, use the derivation statement
below.]

| # | Source | Publisher | Revision / date | Supports |
|---|---|---|---|---|
| 1 | | | | |

**Derivation statement.** Consolidated from project research and from the
external sources cited in section 14. It is a technical reference, not a field
study. No installation described in this guide was performed under the
field-verification standard.

---

## 15. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 0.1.0 | [YYYY-MM-DD] | Initial consolidation of source material; not field-certified. | Preliminary |

