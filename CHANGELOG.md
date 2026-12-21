# Changelog

All notable changes to the control set are recorded here. The gate is versioned because people cite it: a review should state which checklist version it was run against.

## [0.1.0] — 2026-12-21

First public cut.

**Added**
- 100 controls across 9 domains (`checklists/core-100.md`), each with severity and framework mapping
- 6 vertical checklists: IoT firmware, mobile app, payments, cloud-native, multi-tenant, web & ops
- 9 auditor role prompts + 1 orchestrating lead
- Playbook A (pre-build review), Playbook B (pre-launch gate)
- Gate sign-off template, review report template
- Semgrep rule for Python dynamic dispatch
- Installable skill: `skills/launch-gate/`

**Known gaps (v0.2 targets)**
- English translation of the full 100 controls and role prompts (README and skill are English-first; the control text is still Chinese)
- Controls 2.16, 4.10, 4.11, 5.15, 6.12, 6.13, 8.18 and 2.17 are drafted but not yet merged — they come from recent incident patterns and need a second independent source each before they enter the numbered set
- No automated check that every control has a framework mapping

## Versioning

- **Major** — domains added or removed, or numbering reassigned
- **Minor** — controls added within existing domains
- **Patch** — wording, mappings, typos

Adding a control never renumbers existing controls, because external documents cite them.