---
id: epideictic
title: Epideictic oratory
kind: term
in_set: "[[branches-of-oratory]]"
names:
  greek: [epideiktikos]
  latin: [genus demonstrativum]
  english: [epideictic oratory, ceremonial oratory, demonstrative oratory]
description: "The branch of oratory for public occasions in the present, aimed at praise or blame."
answers_question: "What is epideictic oratory, and why does it matter beyond ceremonies?"
part_of: ["[[branches-of-oratory]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[judicial]]", "[[deliberative]]", "[[progymnasma-encomium]]", "[[special-topics-epideictic]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 1.9
  - Cicero, De Inventione 2.59
  - Cicero, De Oratore 2.84.340-2.85.349
silva_url: https://rhetoric.byu.edu/Branches%20of%20Oratory/Epideictic.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [epideictic, ceremonial, praise, blame, values]
date_drafted: 2026-12-16
review_status: reviewed
reviewed_on: 2026-12-23
---

# Epideictic oratory

## What epideictic oratory is
<!-- type: concept -->

Epideictic oratory comes from a Greek word meaning "fit for display" and is also called ceremonial or demonstrative. Cicero and the Rhetorica ad Herennium call it *genus demonstrativum*.

It addresses public occasions in the here and now, such as funerals, and aims at praise or blame. Aristotle assigned it the [special topics of virtue and vice](../topics-of-invention/special-topics-epideictic.md). Students trained for it through progymnasmata such as the [encomium](../progymnasmata/progymnasma-encomium.md).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | epideiktikos |
| Latin | genus demonstrativum |
| English | epideictic oratory, ceremonial oratory, demonstrative oratory |
| Related | [Judicial oratory](judicial.md), [deliberative oratory](deliberative.md), [special topics of epideictic oratory](../topics-of-invention/special-topics-epideictic.md), [encomium](../progymnasmata/progymnasma-encomium.md) |

## When it works and when it misfires
<!-- type: principle -->

Epideictic writing restates what a community values by praising or blaming someone in its name. It succeeds through specific deeds and fails through generic praise that could fit anyone.

Praise also gives advice. Aristotle saw that the two share a form: "one should be proud of what one has earned, not of what luck brought" is counsel, and the same thought said of a person becomes praise (Rhetoric 1.9.35-36). Laurent Pernot builds on this in Epideictic Rhetoric (2015). Ceremonial praise was never only display, because holding up one person's deeds tells the whole audience what to keep doing.

A recognition note works the same way. It looks back at one writer, but everyone else reads it as guidance, so it misfires when the deed it praises isn't one the team actually wants repeated.

## Example: the recognition note after a failed release
<!-- type: example -->

A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. The writer who rebuilt the guide on Saturday morning gets a note in the team channel. That note is the epideictic document. It speaks to the present and holds up a value the team wants to keep.

"Priya had a corrected guide live by 9 a.m. Saturday. Before posting it, Priya ran every step on a clean machine and listed the versions tested, so support could link to it with confidence and the ticket count dropped by noon. That is the habit we want: fix it, then show how you know it works."

The praise works because each sentence names a deed, and the deeds add up to the value in the last line. Swap in "tireless dedication" and "going above and beyond" and the note could be about anyone, which tells the rest of the team nothing about what the organization rewards.

## Machine rhetorics: generic praise
<!-- type: machine-rhetorics -->

Ask a model to "write a thank-you post for Priya for fixing the install guide" and the draft praises Priya's "tireless dedication" and "invaluable contribution to the team." Every line could be said of anyone.

**Claim:** Generated tributes and recognition posts tend toward interchangeable praise.

**Grounds:** Without specific deeds in the prompt, a model can only produce praise that fits anyone, which readers recognize as generic.

**Qualifier:** Supplying the deeds fixes most of this; the value still has to come from the writer.

The prompt block below applies the branch. Drop it into a larger prompt that already states the task.

```markdown
## Principle: branch of oratory
This document is epideictic. It speaks to the present and praises
a person or team for a value the reader shares.
- Name the value in one sentence, near the end.
- Tie every line of praise to a deed in the Reference section.
  Use no praise that would fit anyone.
- Leave out policy proposals and verdicts about the process.

## Reference: the deeds
[List what the person did, when, and what it made possible.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "epideictic oratory," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 1.9; Cicero, *De Inventione* 2.59; Cicero, *De Oratore* 2.84.340-2.85.349 (cited by Silva).
- Rhetorica ad Herennium 1.2; Cicero, De Inventione 1.7 (genus demonstrativum).
- Laurent Pernot, Epideictic Rhetoric: Questioning the Stakes of Ancient Praise (University of Texas Press, 2015).
