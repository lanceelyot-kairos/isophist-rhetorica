---
id: partitio
title: Partitio
kind: term
in_set: "[[parts-of-an-oration]]"
names:
  greek: []
  latin: [partitio, divisio]
  english: [division, outline]
description: "The part of an oration that outlines what will follow, based on the point at issue."
answers_question: "What is the partitio, and why preview a document's structure?"
position: 3
part_of: ["[[parts-of-an-oration]]", "[[arrangement]]"]
precedes: ["[[confirmatio]]"]
follows: ["[[narratio]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[stasis]]", "[[epanodos]]", "[[memory]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 1.10.17
  - Cicero, De Inventione 1.22-23
  - Quintilian 4.5
silva_url: https://rhetoric.byu.edu/Canons/Arrangement/Partitio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [partitio, divisio, outline, preview, roadmap]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Partitio

## What partitio is
<!-- type: concept -->

Partitio is Latin for "division." It is also called *divisio*, and in English the division or outline.

It follows the statement of facts ([narratio](narratio.md)). The speaker outlines what is coming, according to the point at issue ([stasis](../canons-of-rhetoric/stasis.md)). Quintilian says it blends with the *propositio* and helps the audience's [memory](../canons-of-rhetoric/memory.md).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | partitio, divisio |
| English | division, outline |
| Related | [Stasis](../canons-of-rhetoric/stasis.md), [epanodos](../figures-of-repetition/epanodos.md), [memory](../canons-of-rhetoric/memory.md) |

## When it works and when it misfires
<!-- type: principle -->

A preview helps readers of longer texts hold the structure in mind, and it commits the writer to delivering what was promised, a pattern taken up by [epanodos](../figures-of-repetition/epanodos.md). In short texts it is overhead. It also misfires when the body breaks the promise, adding sections or changing their order, so the preview misleads.

In a report, a one-sentence roadmap after the background works well, as long as the section headings use the same names in the same order.

## Example: a roadmap the report keeps
<!-- type: example -->

An audit report's second paragraph says: "This report covers three findings: access, backups and logging, then recommends fixes for each." Readers know the shape before they start, and the report follows it exactly: three sections, three recommendations.

The partitio outlines what is coming. It helps readers find their way and lets them hold the writer to the plan. Here the partitio is short and precise, and the report keeps its promise, so readers trust it. The IT director jumps straight to the backups section, which is the one their team owns.

## Machine rhetorics: promises a draft must keep
<!-- type: machine-rhetorics -->

Generated documents often include a roadmap paragraph that the body then fails to follow, adding sections or changing their order. A model writing a long document should be given the outline and asked to follow it exactly.

**Claim:** Generated documents often include a roadmap paragraph that the body then fails to follow.

**Grounds:** Long generated texts drift from their opening outline.

The block below applies partitio inside a larger prompt that already states the task.

```markdown
## Principle: partitio
State the sections in the Reference section in one sentence, then
write them in that order with the same names.
- Do not add sections.

## Reference: sections
[List the sections in order.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "partitio," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 1.10.17; Cicero, *De Inventione* 1.22-23; Quintilian 4.5 (cited by Silva).
