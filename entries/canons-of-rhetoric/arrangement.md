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
related: ["[[parts-of-an-oration]]", "[[invention]]", "[[style]]", "[[virtues-of-style]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.13-19
  - Cicero, De Inventione 1.7
  - Cicero, De Oratore 1.31.143
  - Roberto Sebastian Leon, Copia Rerum (dissertation, University of Maryland, 2023)
silva_url: https://rhetoric.byu.edu/Canons/Arrangement.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [arrangement, dispositio, taxis, structure, outline]
date_drafted: 2026-12-16
review_status: reviewed
reviewed_on: 2026-12-28
---

# Arrangement

## What arrangement is
<!-- type: concept -->

Arrangement is the second of the five canons. Its Latin name is *dispositio* and its Greek name *taxis*, both meaning a setting in order.

It concerns how speech or writing is ordered. In ancient rhetoric it meant the order of the parts of an oration. It has broadened to cover the ordering of any discourse, especially at large scale. The classical oration had six parts, set out in [parts of an oration](../parts-of-an-oration/parts-of-an-oration.md).

Cicero matched appeals to parts: ethos in the introduction, logos through the middle four parts, pathos in the conclusion.

The six parts were never the whole of arrangement. Roberto Leon's dissertation *Copia Rerum* (2023) reads the history of rhetoric as a history of arrangement and recovers structural terms from ancient, medieval and Renaissance teachers, among them *kephalaia*, *ideai*, *modi positionum* and *figura rerum*. He draws attention to middle-sized structures, larger than a sentence and smaller than a speech, that can be fitted into many kinds of discourse. He also argues that the parts of an oration can themselves be treated as figures of discourse, as they were in the tradition that follows Erasmus.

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

Good arrangement serves the reader's path: what they need first, what they need to accept before the next point, where they will act. Sound ordering also supports clarity, one of the [virtues of style](virtues-of-style.md).

Arrangement works at more than one scale. A whole document has an order, and so does each section, list and paragraph inside it. A document can succeed at one scale and fail at another, as when the sections are in the right order but each one buries its main point.

It misfires when material follows the order the writer found it in, or the order of the team that produced it, rather than the order of the reader's questions. Those orders feel natural to the writer, which is why the problem is hard to see from inside.

Modern writing research describes genres as a series of moves. The older units Leon recovers give arrangement a vocabulary for those moves that does not depend on one fixed template.

## Example: reordering a help article
<!-- type: example -->

A support writer inherits a help article on exporting reports. It opens with three paragraphs on the history of the export feature, then the steps, then a note that exports over 50,000 rows fail. Support tickets show what readers actually do: they skim for the steps, miss the size limit and file a ticket when the export breaks.

The writer rearranges the same content by the reader's path. The title becomes "Export a report." The first line states the limit, because it decides whether the reader can proceed at all. The numbered steps follow, then a troubleshooting section for the two errors support sees most. The history moves to a single linked sentence at the bottom. No sentence was rewritten, yet tickets about failed exports drop, because the order now matches the order of the reader's questions.

## Machine rhetorics: an outline before the draft
<!-- type: machine-rhetorics -->

Ask a model for a 3,000-word onboarding guide in one pass and the sections tend to repeat each other: security comes up in the introduction, again under accounts and again in the closing checklist. Ask first for an outline that names each section's single job and the order the reader needs them, approve that outline, then generate each section against it, and the repetition mostly disappears.

**Claim:** Arrangement is where long generated documents most often fail: sections repeat, drift or arrive out of order.

**Grounds:** Generating an outline first and then each section against it is a widely used workaround, which treats arrangement as a separate step.

**Qualifier:** Outlining first reduces drift. It does not choose the right order for the reader, which still has to come from the writer.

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
- Roberto Sebastian Leon, *Copia Rerum: Histories and Theories of Rhetorical Arrangement* (dissertation, University of Maryland, College Park, 2023). <https://drum.lib.umd.edu/items/bb1cb665-a2dc-40da-a964-a8cb00a62e8e>
