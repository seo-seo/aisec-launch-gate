# Security Policy

## Scope

This repository contains **defensive review material**: checklists, role prompts, playbooks, templates and a Semgrep rule. It contains no executable product code that processes untrusted input at runtime.

That said, two kinds of reports are welcome:

1. **A control is wrong or dangerous.** A checklist item that, if followed, would create a false sense of safety, or that contradicts the framework it cites.
2. **Material that should not be public.** Something in this repo that discloses a real system's weakness, a customer's identity, a credential, or an unremediated vulnerability.

## Reporting

Open a private security advisory on this repository, or email the maintainer listed in `README.md`.

Please do not open a public issue for category 2.

We aim to acknowledge within 5 working days.

## What we will not do

- We do not publish exploits, proof-of-concept attacks, payloads, or bypass instructions.
- We do not accept contributions whose purpose is offensive capability, regardless of stated intent.
- We do not accept "this control is unnecessary because our product handles it" as a change request.

## Disclosure of findings from our own pipeline

Our checklist is maintained by a daily vulnerability-intelligence pipeline. When that pipeline surfaces a defect in a third-party project, we report it to the maintainer or through the relevant CNA first, and only describe it publicly after a fix or a disclosure window has passed. Items in this repo describe **patterns and controls**, not live unpatched targets.