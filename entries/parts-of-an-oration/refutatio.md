---
id: refutatio
title: Refutatio
kind: term
in_set: "[[parts-of-an-oration]]"
names:
  greek: []
  latin: [refutatio]
  english: [refutation]
description: "The part of an oration that answers the opponent's counterarguments."
answers_question: "What is the refutatio, and why address objections?"
position: 5
part_of: ["[[parts-of-an-oration]]", "[[arrangement]]"]
precedes: ["[[peroratio]]"]
follows: ["[[confirmatio]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[confirmatio]]", "[[progymnasma-refutation]]"]
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.42-51
  - Quintilian 5.13
silva_url: https://rhetoric.byu.edu/Canons/Arrangement/Refutatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [refutatio, refutation, objections, counterargument]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Refutatio

## What refutatio is
<!-- type: concept -->

Refutatio is Latin for "refutation."

It follows the proof ([confirmatio](confirmatio.md)) and answers the opponent's counterarguments. The [refutation](../progymnasmata/progymnasma-refutation.md) exercise was designed to prepare students for it.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | refutatio |
| English | refutation |
| Related | [Confirmatio](confirmatio.md), [refutation](../progymnasmata/progymnasma-refutation.md) |

## When it works and when it misfires
<!-- type: principle -->

Answering objections shows readers the writer has considered them, which builds trust. Ignoring a known objection leaves it standing in the reader's mind. The refutatio misfires when it answers a weaker version of an objection than the one readers hold, or gives the opposing case more room than the writer's own.

In a proposal, answer the objections the decision makers have actually raised, each with a sentence of evidence. An objection that needs more room can go in an appendix, with a pointer from the main text.

## Example: answering the real objections
<!-- type: example -->

A proposal for a new documentation platform anticipates two objections, cost and disruption, and answers each with a sentence of evidence: "The vendor has agreed to a fixed price for three years. The migration runs in parallel with the old system for a month, so no writer loses access."

The refutatio answers counterarguments. These are the objections the budget committee actually raised last time, so answering them in advance removes the main obstacles. A third objection, training time, is answered in an appendix with the vendor's training plan.

## Machine rhetorics: strawman objections
<!-- type: machine-rhetorics -->

Generated refutations often answer weak versions of objections that are easy to dismiss. A model inventing objections will pick ones it can answer. Real objections come from the people who will decide.

**Claim:** Generated refutations often answer weak versions of objections that are easy to dismiss.

**Grounds:** A model choosing objections will tend to pick ones it can answer.

The block below applies refutatio inside a larger prompt that already states the task.

```markdown
## Principle: refutatio
Answer each objection in the Reference section, in the decision-
makers' own words, with one sentence of evidence.
- Do not add objections.

## Reference: objections and evidence
[List the real objections and the evidence that answers each.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "refutatio," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.42-51; Quintilian 5.13 (cited by Silva).
