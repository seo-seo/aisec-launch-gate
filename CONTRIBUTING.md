# Contributing

Thanks for considering a contribution. This repository has an unusually narrow definition of "good" — please read this before opening a PR.

## What we accept

| Type | Yes | Notes |
|---|---|---|
| A new control | ✅ | Must be *checkable*: a reviewer must be able to answer conforms / does-not-conform with evidence |
| A sharper wording of an existing control | ✅ | Most valuable contribution type. Vague controls are the main failure mode |
| A framework mapping fix | ✅ | Cite the framework version and section |
| A vertical checklist (new form factor) | ✅ | Must come with at least one real deployment shape it applies to |
| A mechanical enforcement (rule, script, CI check) | ✅ | Turns a control from "remember this" into "cannot ship without it" |
| A translation | ✅ | Must be a native-quality rewrite, not machine translation |
| Offensive technique, payload, PoC, bypass | ❌ | Never, regardless of framing |

## The bar for a control

A control is only accepted if all four hold:

1. **Checkable** — someone can mark it pass or fail without a debate.
2. **Consequential** — failing it changes what an attacker could do, not just what a document says.
3. **Sourced** — it traces to a public incident, a framework item, or a reproducible defect class. "Best practice" alone is not a source.
4. **Non-duplicative** — it is not already covered by an existing item; if it sharpens one, edit that one instead.

## How to add a control

1. Pick the domain (1–9) and check `checklists/core-100.md` for an existing item that already covers it.
2. If it sharpens an existing item, propose a wording change — that is preferred over adding item 101.
3. If it is genuinely new, provide: the control text, severity when missing, framework mapping, evidence level, and one concrete case where its absence caused harm.
4. Numbering: new items take the next free number in the domain (e.g. `2.16`). Do not renumber existing items — people cite them.

## Style

- Write for a product engineer, not a security specialist. If a term is needed, define it once.
- Prefer "who does what, and what evidence proves it" over "should be secure".
- No marketing language. No "revolutionary", no "best-in-class".
- Chinese and English are both first-class; a PR that only improves one language is fine.

## Review

Maintainer review targets one week. A PR may be declined for being unverifiable even if it is correct — that is not a judgement on the finding.