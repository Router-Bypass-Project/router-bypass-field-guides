# Equipment Images

**No images are included in the initial release.**

This directory documents the policy that applies if and when images are added.

---

## Why empty

Two reasons, both deliberate:

1. **Licensing.** Many useful equipment photographs are CC BY-SA, whose share-alike terms conflict with this project's CC BY 4.0 license. Including them safely requires a decision that has not been made. See [`LICENSING.md`](../LICENSING.md).
2. **Sanitization.** Equipment photographs routinely contain serial numbers, MAC addresses and default passwords. Publishing those is irreversible.

An empty directory is the honest state. A directory full of inconveniently-licensed, partially-redacted images would be worse than nothing.

---

## What will be accepted, when the policy is settled

**Original photography** taken by a contributor who owns it and licenses it CC BY 4.0.

Requirements:

- Photographer is the rights holder and confirms it
- **Every identifier redacted** — serial, MAC, Wi-Fi password, account number, any address text
- PNG or JPEG, unmodified — do not upscale
- 1000px or greater on the long edge where possible
- Descriptive filename: `<model>_<rev>_<view>.png`

**Third-party material** is subject to the unresolved share-alike question and is not accepted at this time.

---

## Mandatory redaction

Every image of an equipment label must have all of the following removed:

- Serial number
- MAC address
- Wi-Fi password or default key
- Account or subscriber number
- Any address or location text

A redacted image is useful. A leak is permanent — it survives in git history after deletion.

## Source recording

Every image needs a matching record in [`sources/`](../sources/): source, license, and the exact attribution string required.
