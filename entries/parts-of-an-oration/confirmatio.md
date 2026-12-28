---
id: confirmatio
title: Confirmatio
kind: term
in_set: "[[parts-of-an-oration]]"
names:
  greek: [pistis]
  latin: [confirmatio]
  english: [proof, confirmation]
description: "The main body of a speech, where the speaker offers logical proof."
answers_question: "What is the confirmatio, and how should the main argument be built?"
position: 4
part_of: ["[[parts-of-an-oration]]", "[[arrangement]]"]
precedes: ["[[refutatio]]"]
follows: ["[[partitio]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[logos]]", "[[progymnasma-confirmation]]", "[[refutatio]]"]
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.24-41
  - Cicero, De Oratore 3.52-201
  - Quintilian 5.1-12
silva_url: https://rhetoric.byu.edu/Canons/Arrangement/Confirmatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [confirmatio, proof, argument, evidence, logos]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Confirmatio

## What confirmatio is
<!-- type: concept -->

Confirmatio is the Latin name for the proof, also called the confirmation. Its Greek name is *pistis*.

It follows the outline ([partitio](partitio.md)) and forms the body of the speech, where the speaker offers arguments as proof. The appeal to [logos](../persuasive-appeals/logos.md) dominates here.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | pistis |
| Latin | confirmatio |
| English | proof, confirmation |
| Related | [Logos](../persuasive-appeals/logos.md), [confirmation](../progymnasmata/progymnasma-confirmation.md), [refutatio](refutatio.md) |

## When it works and when it misfires
<!-- type: principle -->

Proof persuades when each claim has evidence the audience accepts, in an order that builds. Strongest arguments usually go first or last, not buried in the middle. The confirmatio misfires when claims arrive without evidence, or when evidence piles up with no claim to tell readers what it shows.

In a proposal or business case, this is the justification section. Pair each reason with its evidence, and order the reasons by what the decision makers care about most.

## Example: the case in a proposal, with evidence
<!-- type: example -->

A proposal for a documentation tool has a justification section that gives three reasons, each with data: support tickets about setup avoided (estimated 600 a year, based on a pilot), writer hours saved (12 a week, measured over a month) and a pilot team's result (time to publish down from five days to two).

The confirmatio is the body of the argument, where the proof is offered. Each reason is a claim with its evidence, and the order runs from the reason the budget committee cares most about to the one they care least about. The committee asks one question, about the pilot's size, and approves.

## Machine rhetorics: claims without grounds
<!-- type: machine-rhetorics -->

Generated arguments often assert benefits without evidence, producing a confirmatio of claims alone: "This tool will improve efficiency and reduce costs." A model can only supply evidence that is in what it was given. The writer has to provide the numbers.

**Claim:** Generated arguments often assert benefits without evidence, producing a confirmatio of claims alone.

**Grounds:** A model can only supply evidence that it has been given.

The block below applies confirmatio inside a larger prompt that already states the task.

```markdown
## Principle: confirmatio
Present each reason in the Reference section as a claim followed by
its evidence.
- Use only the evidence given.
- Order the reasons by importance to the reader.
- Mark any reason that has no evidence.

## Reference: reasons and evidence
[List each reason and its evidence.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "confirmatio," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.24-41; *De Oratore* 3.52-201; Quintilian 5.1-12 (cited by Silva).
