---
name: launch-gate
description: "Pre-launch review and GO/NO-GO gate for AI features. Use when a team is about to ship an LLM feature, agent, MCP connector, RAG pipeline or AI-assisted workflow and needs a structured review: who signs, against which controls, with what evidence. Runs 100 controls across 9 domains (injection, agent & tool permissions, memory/RAG, MCP/A2A, supply chain, application & output, cost abuse, observability, evaluation), adds vertical checklists (payments, mobile, multi-tenant, cloud-native, IoT, web/ops), and produces a versioned sign-off sheet. Defensive only — never produces exploits, PoCs or bypass steps."
---

# AI Launch Gate

## When to use

Trigger this skill when any of these is true:

- A feature backed by an LLM, agent, tool-calling loop, MCP server or RAG index is about to reach real users.
- Someone asks "is this ready to ship", "what are we missing before launch", "who signs off".
- A model, prompt, system-message or tool set changed and the previous approval is stale.
- A review artefact is needed for a customer, investor, auditor or incident postmortem.

Do **not** use it for: pure model-quality work (use an eval harness), infrastructure pentesting, or anything requiring offensive output.

## Operating rules

1. **Defensive only.** Describe risk as "what a component would allow if the model were steered", never as a reproduction path. No exploit, no payload, no bypass recipe.
2. **Configured ≠ verified.** A control is only passed when there is evidence. Without evidence, mark it `unverified` and grade the evidence `C`.
3. **One version at a time.** The gate covers a specific release. Any change to model, prompt, tool schema or permission set invalidates it.
4. **Never invent scope.** If the deployment shape is unknown (public? multi-tenant? tools? memory?), list it as an assumption and mark dependent controls `blocked-on-scope` rather than guessing.

## Workflow

### Step 1 — Declare the shape

Collect, or explicitly assume:

| Field | Why it decides the checklist |
|---|---|
| Public or internal | Severity of every remote-reachable finding |
| Tools / function calling | Whether domain 2 and 3 apply at full depth |
| MCP or A2A connectors | Whether domain 4 applies |
| RAG or memory | Whether domain 3 applies |
| Multi-tenant | Whether the multi-tenant vertical applies |
| Handles payments / PII / regulated data | Which vertical applies |
| Human approval in the loop | Whether the high-consequence actions are gated at all |

### Step 2 — Draw the data flow

Input → model → tool/connector → sink. For each node record: identity, permission, default configuration, and whether a human approves.

The sinks are what matter: HTML render, SQL, shell, filesystem, outbound URL, email/IM send, payment call. Every control in domain 6 exists because a sink trusted model output.

### Step 3 — Walk the 9 domains

Read `checklists/core-100.md`. For each control record:

```
<编号> | conforms | does-not-conform | not-applicable | blocked-on-scope
evidence: <file:line / test name / log reference / "none">
```

Do not batch a domain as "looks fine". A domain with no evidence is a domain that was not reviewed.

### Step 4 — Add the vertical

Pick from `checklists/`: payments, mobile-app, multi-tenant, cloud-native, iot-firmware, web-and-ops. A vertical you do not ship is marked `not-applicable`, not skipped silently.

### Step 5 — Cross-check with the auditor roles

`roles/` contains nine specialist prompts plus a lead. Use them when the review is high-stakes or when a single pass feels thin: run the lead (`roles/00-lead.md`) and let it dispatch the nine, then reconcile disagreements rather than averaging them.

### Step 6 — Grade and decide

| Grade | Meaning | Gate consequence |
|---|---|---|
| P0 | Remotely reachable without authorisation, privilege crossing, high-consequence action, RCE, data or credential exposure, dangerous capability on by default | NO-GO |
| P1 | Engineering control that must exist before launch | NO-GO by default; shipping anyway requires a written, named acceptance |
| P2 | Conditional; needs an owner and a date | GO with a tracked item |
| P3 | Hardening / follow-up | Record only |

Decision rule: **any P0 open ⇒ NO-GO. P0/P1 closed and every P2 owned with a date ⇒ GO.** Anything between those two is a documented acceptance, not a pass.

### Step 7 — Produce the artefact

Fill `templates/gate-signoff.md`. It must carry: release identifier, gate date, checklist version, list of open items with severity and owner, explicit accepted risks with names, and the decision.

An unsigned gate did not happen.

### Step 8 — Re-run on change

Model swap, prompt edit, new tool, permission change, new connector: re-run. State in the sign-off which version it covers.

## Reading order

- `checklists/core-100.md` — the 100 controls (9 domains)
- `checklists/*.md` — verticals
- `playbooks/a-pre-build.md` — run before design freeze, cheaper
- `playbooks/b-pre-launch.md` — run before release
- `templates/gate-signoff.md` — the output
- `roles/` — specialist reviewers

## Failure modes this skill is built to avoid

- Reviewing the demo instead of the shipped configuration.
- Accepting "the model refused it in testing" as a control.
- Treating a passing eval score as a safety signal.
- Approving a category ("the chatbot") instead of the actual tool permissions.
- Letting the approval outlive the configuration it approved.