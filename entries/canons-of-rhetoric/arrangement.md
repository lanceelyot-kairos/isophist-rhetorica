---
id: arrangement
title: Arrangement
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: [taxis]
  latin: [dispositio]
  english: [arrangement, organization]
description: "The canon concerned with ordering speech or writing, from the parts of an oration to the structure of any document."
answers_question: "What is arrangement in rhetoric, and how did the classical oration order its parts?"
position: 2
part_of: ["[[canons-of-rhetoric]]"]
precedes: ["[[style]]"]
follows: ["[[invention]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[parts-of-an-oration]]", "[[invention]]", "[[style]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.13-19
  - Cicero, De Inventione 1.7
  - Cicero, De Oratore 1.31.143
silva_url: https://rhetoric.byu.edu/Canons/Arrangement.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [arrangement, dispositio, taxis, structure, outline]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Arrangement

## What arrangement is
<!-- type: concept -->

Arrangement (*dispositio* or *taxis*) concerns how speech or writing is ordered. In ancient rhetoric it meant the order of the parts of an oration; it has broadened to cover the ordering of any discourse, especially at large scale. The classical oration had six parts, set out in [parts of an oration](../parts-of-an-oration/parts-of-an-oration.md).

Cicero matched appeals to parts: ethos in the introduction, logos through the middle four parts, pathos in the conclusion.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | taxis |
| Latin | dispositio |
| English | arrangement, organization |
| Related | [Parts of an oration](../parts-of-an-oration/parts-of-an-oration.md), [invention](invention.md), [style](style.md) |

## When it works and when it misfires
<!-- type: principle -->

Good arrangement serves the reader's path: what they need first, what they need to accept before the next point, where they will act. Silva notes that sound ordering also supports the virtue of clarity.

## Example: reordering a help article
<!-- type: example -->

A support writer inherits a help article on exporting reports. It opens with three paragraphs on the history of the export feature, then the steps, then a note that exports over 50,000 rows fail. Support tickets show what readers actually do: they skim for the steps, miss the size limit and file a ticket when the export breaks.

The writer rearranges the same content by the reader's path. The title becomes "Export a report." The first line states the limit, because it decides whether the reader can proceed at all. The numbered steps follow, then a troubleshooting section for the two errors support sees most. The history moves to a single linked sentence at the bottom. No sentence was rewritten, yet tickets about failed exports drop, because the order now matches the order of the reader's questions.

## Machine rhetorics: an outline before the draft
<!-- type: machine-rhetorics -->

Ask a model for a 3,000-word onboarding guide in one pass and the sections tend to repeat each other: security comes up in the introduction, again under accounts and again in the closing checklist. Ask first for an outline that names each section's single job and the order the reader needs them, approve that outline, then generate each section against it, and the repetition mostly disappears.

**Claim:** Arrangement is where long generated documents most often fail: sections repeat, drift or arrive out of order.

**Grounds:** Generating an outline first and then each section against it is a widely used workaround, which treats arrangement as a separate step.

**Qualifier:** Outlining first reduces drift; it does not choose the right order for the reader, which still has to come from the writer.

The block below applies arrangement inside a larger prompt that already states the task.

```markdown
## Principle: arrangement
Arrange this document by the reader's path, not by the order the
material was found.
- Before drafting, list the sections in order and give each one job.
- Put first what the reader must know to decide whether to go on.
- Mention each topic in one section only; elsewhere, point to it.

## Reference: the reader's path
[Describe who reads this, what they are trying to do and the questions they will ask, in order.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "arrangement," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 3.13-19; Cicero, *De Inventione* 1.7; *De Oratore* 1.31.143 (cited by Silva).
