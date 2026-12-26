# Backlog: controls that are not in the 100 yet

Eight controls came out of two months of reviews, got written up, and were then
held back. The reason is the same for all eight: the claim they make is sound,
but we have only one source for it. Every control in
[`checklists/core-100.md`](../checklists/core-100.md) carries at least two
independent sources, and that rule is the reason the list is worth signing.
Adding a single-source item would spend the credibility of the other 100.

So they live here, unnumbered and unpublished, until a second source shows up.

| Working id | What it asks | Status |
|---|---|---|
| 2.16 | Whether each call sequence has its own authorisation unit, instead of one authorisation covering a whole session | one source, pending |
| 2.17 | Whether gate checks run in a defined order, and what happens when a later check invalidates an earlier pass | one source, pending |
| 4.10 | Whether the tool set is filtered per call and per branch, not just per agent | one source, pending |
| 4.11 | Whether an approval is bound to a scope (which arguments, how long, how many uses) | one source, pending |
| 5.15 | Whether a model artifact that is not weights (tokenizer, config, adapter) is treated as executable components | one source, pending |
| 6.12 | Whether matching is complete: every chunk that should be retrieved is retrievable in at least one query form | one source, pending |
| 6.13 | Whether reference resolution has defined boundaries when a citation points outside the retrieved set | one source, pending |
| 8.18 | Whether collected metrics share one source of truth for the condition being measured | one source, pending |

## What "pending" means

- **Numbering is reserved, not assigned.** 2.16 and 2.17 would land inside
  domain 2; adding them renumbers nothing else, because nothing after 2.15
  exists yet in that domain. The same holds for the other six.
- **No text is published here.** A one-line summary is enough to track the idea;
  writing the pass criterion before the second source exists is how a checklist
  starts inventing requirements.
- **When a second source arrives**, the item gets a criterion, a severity, a
  framework mapping, and a line in [CHANGELOG](../CHANGELOG.md). Until then the
  count stays at 100.

If you are running the gate and one of these keeps coming up in your own
reviews, that is a second source. Open an issue with the case.
