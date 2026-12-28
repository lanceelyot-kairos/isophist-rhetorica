---
id: elenchus
title: Elenchus
kind: term
in_set: "[[figures-of-refutation]]"
names:
  greek: [elenchus]
  latin: []
  english: [cross-examination, logical refutation]
description: "A logical refutation."
answers_question: "What is elenchus?"
part_of: ["[[figures-of-refutation]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[erotema]]", "[[apophasis]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/E/%7Eelenchus.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [elenchus, refutation, cross-examination, Socratic method]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Elenchus

## What elenchus is
<!-- type: concept -->

Elenchus comes from the Greek for "cross-examination," which is also its usual English name.

It is a logical refutation. Silva gives only that brief definition. The term is best known from Plato's dialogues, where Socrates refutes a claim by drawing out its contradictions through questions.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | e-len'-kus |
| Greek | elenchus |
| Latin | None recorded |
| English | cross-examination, logical refutation |
| Related | [Erotema](erotema.md), [apophasis](apophasis.md) |

## When it works and when it misfires
<!-- type: principle -->

Refutation by questions lets the other party reach the contradiction, which persuades more than being told. It turns hostile when the questions feel like a trap. It also fails when the questions rest on a premise the other party never held.

In a plan review or a design critique, ask questions that set the plan's own dates, numbers or goals against each other. Let the presenter find the gap and propose the fix.

## Example: cross-examining a plan
<!-- type: example -->

A program manager presents a release plan: launch on June 1, three weeks of testing, code freeze next week. A reviewer asks: "If the launch date is fixed, and testing needs three weeks, and the code freezes next week, when does testing happen?" The plan's gap appears without the reviewer having to assert it.

Elenchus is logical refutation by cross-examination, best known from Plato's dialogues. The reviewer does not say the plan is wrong. The questions draw out its contradiction from the plan's own premises. The manager moves the freeze up a week, and the release ships on time.

## Machine rhetorics: questions that test claims
<!-- type: machine-rhetorics -->

Asking a model to cross-examine a draft's claims is a practical use of elenchus in revision. A prompt that asks for questions exposing contradictions among the draft's own statements finds gaps the writer missed.

**Claim:** Asking a model to cross-examine a draft's claims is a practical use of elenchus in revision.

**Grounds:** Questions that set a draft's own premises against each other expose gaps the writer missed.

The block below applies elenchus inside a larger prompt that already states the task.

```markdown
## Principle: elenchus
Cross-examine the plan in the Reference section by asking questions
that expose any contradiction among its own statements.
- Ask only questions the plan's own facts raise.
- Do not propose fixes.

## Reference: plan
[Paste the plan.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "elenchus," rhetoric.byu.edu. CC BY 3.0.
- Silva Rhetoricae lists no primary sources for this figure.
