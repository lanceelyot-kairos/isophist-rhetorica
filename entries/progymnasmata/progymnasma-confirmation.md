---
id: progymnasma-confirmation
title: Confirmation
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [kataskeue]
  latin: [confirmatio]
  english: [confirmation]
description: The sixth progymnasma, the mirror of refutation, in which a student argues that a story or claim is true or probable, using the opposite criteria.
answers_question: How did students confirm a narrative, and how does confirmation mirror refutation?
position: 6
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-commonplace]]"]
follows: ["[[progymnasma-refutation]]"]
opposes: ["[[progymnasma-refutation]]"]
prepares_for: ["[[progymnasma-thesis]]", "[[confirmatio]]"]
employs: []
related: ["[[progymnasma-narrative]]", "[[in-utramque-partem]]"]
domain: stable
status: draft
sources:
  - Aphthonius, Progymnasmata, on confirmation
  - Hermogenes (attributed), Progymnasmata, on confirmation
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Confirmation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [confirmation, kataskeue, criteria, probability]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Confirmation

## What the confirmation exercise is
<!-- type: concept -->

Confirmation is *kataskeue* in Greek and *confirmatio* in Priscian's Latin.

It defends a story or claim. It uses the same structure as [refutation](progymnasma-refutation.md) with every criterion reversed. Where refutation calls an account obscure, confirmation shows it is clear. Where refutation calls it impossible, confirmation shows it could happen.

Because the two exercises share one structure, a student can confirm the same story they have just refuted. Doing so shows that a claim's strength depends on the case made for it, and it prepares the student to anticipate the other side. Full two-sided argument comes later, in the [thesis](progymnasma-thesis.md).

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | kataskeue |
| Latin | confirmatio (Priscian) |
| Set and position | [Progymnasmata](progymnasmata.md), 6 of 14 |
| Previous and next | [Refutation](progymnasma-refutation.md), [commonplace](progymnasma-commonplace.md) |
| Paired with | [Refutation](progymnasma-refutation.md) |
| Criteria (Aphthonius) | manifest, probable, possible, logical, fitting, profitable |

## How to confirm a story
<!-- type: task -->

1. Speak well of the people who tell the story.
2. Summarize the story.
3. Show that it is clear.
4. Show that it is probable.
5. Show that it is possible.
6. Show that it hangs together logically.
7. Show that it is fitting.
8. Show that it serves a good purpose.

## When it works and when it misfires
<!-- type: principle -->

Confirmation is harder than refutation. Finding one weak point in a story is easier than showing that every part holds. A confirmation that only answers the obvious objections leaves the reader to find the others.

The paired criteria also make the limits of each exercise visible. A writer who can confirm and refute the same claim learns which criteria carry the weight in a given case, usually credibility and consistency.

## Example: the same case study, confirmed
<!-- type: example -->

Claim to confirm: the vendor case study from [refutation](progymnasma-refutation.md).

The study names the team and the measurement period (manifest). Teams that stop drafting from scratch do report large time savings on first drafts (probable). The figure applies to drafting alone, where an 80 percent cut is possible (possible).

The study's method matches its claim once the scope is read as drafting (logical). A vendor is well placed to measure use of its own tool (fitting). And a documented saving gives other teams a baseline to test against (profitable).

Set beside the refutation, the example shows that the dispute turns on one question: what the figure measures.

## Machine rhetorics: argue it, then check it
<!-- type: machine-rhetorics -->

A product manager asks a model whether a vendor's case study is credible. The answer is balanced and vague. Asked instead to confirm the case study under the six criteria, and then in a separate request to refute it under the same criteria, the model produces two arguments whose differences show exactly which criteria are weak: the measurement period is clear, but the comparison group is missing.

**Claim:** Asking a model to confirm and then refute the same claim exposes the weak points faster than asking it for a balanced view.

**Grounds:** A request for balance tends to produce a hedged middle position. Two separate one-sided cases, each held to the six criteria, show where each side is strong and where it is thin.

The block below applies confirmation inside a larger prompt that already states the task.

```markdown
## Principle: confirmation
Confirm the claim in the Reference section under each of the six
criteria: clear, credible, possible, logical, consistent and fitting.
- Give one sentence of evidence for each criterion.
- Mark any criterion where the evidence is thin.

## Reference: claim
[Paste the claim or story to confirm.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: confirmation," rhetoric.byu.edu. CC BY 3.0.
- Aphthonius and Hermogenes, *Progymnasmata*, on confirmation. Translation in Kennedy, *Progymnasmata* (2003).
