# AI Launch Gate

**AI features ship with an eval score and no sign-off. This is the sign-off.**

A pre-launch review system for AI products: **100 controls, 9 auditor roles, 2 playbooks, a GO/NO-GO sign-off sheet**. Installable into Claude Code / Cursor / Codex as a skill, readable by a product team without a security background.

[中文说明](./README.zh-CN.md) · [Why a gate, not a checklist](./docs/category.md) · [Changelog](./CHANGELOG.md)

**Site: [aisec.viviai.com](https://aisec.viviai.com/en/)** (also [中文](https://aisec.viviai.com/) and [Deutsch](https://aisec.viviai.com/de/)). Run the assessment in the browser (no account, nothing uploaded, exports a Markdown sign-off sheet), read the [100 controls](https://aisec.viviai.com/en/checklist/), or start with the argument.

## Read first

- **[Reviewing a week before launch](https://aisec.viviai.com/en/notes/two-gates/)**: if security first sees a feature a week before release, its only moves are sign or stop. So there are two gates: one before build, one before launch, one control set.
- **[Three ways a control looks passed and is not](https://aisec.viviai.com/en/notes/configured-is-not-verified/)**: the model refused in a test, the eval score is high, we reviewed it already. What each one skips, and the A/B/C evidence rule that catches it.
- **[What evals, scanners, gateways and gates each cover](https://aisec.viviai.com/en/notes/evals-dont-answer-thursday/)**: four jobs, four owners, and the three artefacts only a gate produces.

---

## The problem this solves

Every AI team now has an eval set. Almost none has an answer to a simpler question:

> **Who signed this off, against what list, and what evidence is on file?**

Evals answer "is the model good at the task". They do not answer "is this safe to put in front of customers on Thursday". Security checklists answer that for security engineers; they assume a reader who knows what SSRF and BFLA mean, and they stop at the code. Neither covers the part where a product manager, an engineer and a founder have to agree that a feature is ready.

So AI features ship on vibes plus a dashboard, and the gap only shows up in an incident review.

**This repo is the missing artefact**: a review that runs *before* the feature ships, produces a versioned sign-off, and can be re-run when the model, the prompt or the tool set changes.

## What's inside

| Asset | What it is | Why it exists |
|---|---|---|
| [`checklists/core-100.md`](./checklists/core-100.md) · [EN](./checklists/core-100.en.md) | 100 controls across 9 domains: injection → agent & tools → memory/RAG → MCP/A2A → supply chain → app & output → cost abuse → observability → evaluation | The list you actually work through, with P0–P3 severity and framework mapping per item |
| [`checklists/`](./checklists) | 6 vertical add-ons: IoT firmware, mobile app, payments, cloud-native, multi-tenant, web & ops | The same gate, adapted to what you are actually shipping |
| [`roles/`](./roles) | 9 auditor role prompts + 1 lead that orchestrates them | Turns "review the AI feature" into a review done by nine specialists, cross-checked |
| [`playbooks/`](./playbooks) | A: pre-build review · B: pre-launch gate | Different timing, different questions; most teams only ever do B and discover A's answers too late |
| [`templates/`](./templates) | Gate sign-off sheet · review report | The artefact that survives the launch: who signed, what was open, what was accepted |
| [`skills/launch-gate/`](./skills/launch-gate) | Installable agent skill | So the gate runs inside the tool your team already works in |
| [`docs/backlog.md`](./docs/backlog.md) | Eight controls held out of the 100 until a second source exists, and why that rule matters |
| [`rules/`](./rules) | Semgrep rule: Python dynamic dispatch | One of the 100 controls, made mechanical. A control that can be enforced beats a control that must be remembered |

## Install

### Claude Code

```bash
git clone https://github.com/<owner>/aisec-launch-gate.git
mkdir -p .claude/skills
cp -r aisec-launch-gate/skills/launch-gate .claude/skills/
```

Then ask: `run the AI launch gate on this repo`.

### Cursor

```bash
mkdir -p .cursor/rules
cp aisec-launch-gate/skills/launch-gate/SKILL.md .cursor/rules/launch-gate.mdc
```

### Codex / other agents

Point the agent at `skills/launch-gate/SKILL.md` and keep the repo next to your project so the `checklists/` and `roles/` paths resolve.

### No agent at all

Open [`templates/gate-signoff.md`](./templates/gate-signoff.md), walk [`checklists/core-100.md`](./checklists/core-100.md), and record verdicts by hand. The gate works on paper; that is deliberate.

## How a run goes

1. **Declare the shape.** Does it use tools? MCP? RAG? memory? multi-tenant? The answer decides which checklist applies.
2. **Draw the data flow.** Input → model → tool/connector → sink (HTML, SQL, shell, file, outbound URL). Mark identity, permission, default config, and whether a human approves at each node.
3. **Walk the 9 domains.** Every item gets conforms / does-not-conform / not-applicable **plus evidence**. "Configured" is not "verified".
4. **Add the vertical.** Payments, mobile, multi-tenant. Whichever you actually ship.
5. **Grade.** P0 open ⇒ NO-GO. P0/P1 closed and P2 owned with a date ⇒ GO. Anything else is a written acceptance with a name on it.
6. **Sign and keep.** [`templates/gate-signoff.md`](./templates/gate-signoff.md), versioned with the release.
7. **Re-run on change.** New model, new prompt, new tool set = a new gate. Readiness covers one version, not the product.

## Relationship to the standards

This is **not** a replacement for OWASP, NIST or ISO, and it does not claim to be one. Every control carries a mapping to the framework it comes from (OWASP LLM Top 10 2025/2026, Agentic ASI, Agentic Skills AST, MCP security guidance, MITRE ATLAS, NIST AI RMF). The gate is the *operational layer* those documents leave to you: who checks, when, against what evidence, and who signs.

If you need the standards themselves, read the standards. If you need to ship on Thursday, use this.

## What this is not

- **Not a scanner.** It does not replace promptfoo, garak, PyRIT or a SAST tool. Several controls assume you already run one and ask what you do with the output.
- **Not a compliance certificate.** Passing the gate is not a claim of conformity with any regulation.
- **Not offensive.** Defensive review only. No exploit, no PoC, no bypass recipe. Findings are described by component and consequence, never by step-by-step reproduction.

## Evidence levels

Every control is graded by how strong its evidence is:

- **A**: verifiable from code/config or a reproducible test in the repo
- **B**: verifiable from a documented run, log or review record
- **C**: judgement call, needs a named owner

A control graded C is not worthless, but it cannot carry a P0 on its own.

## License

- Code and machine-readable rules: **Apache-2.0** ([LICENSE](./LICENSE))
- Checklists, playbooks, role prompts, docs: **CC BY 4.0** ([LICENSE-CONTENT](./LICENSE-CONTENT)). Copy them into your own repo, adapt them, keep the attribution

Security reports: see [SECURITY.md](./SECURITY.md).

## Who maintains this

Maintained by a product team that ships AI features and got tired of answering "is it ready?" from memory. Built from a daily vulnerability-intelligence pipeline: every public AI/agent/MCP incident is abstracted into a pattern and checked against the list, so the gate keeps moving without anyone having to schedule a rewrite.