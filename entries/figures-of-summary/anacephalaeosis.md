---
id: anacephalaeosis
title: Anacephalaeosis
kind: term
in_set: "[[figures-of-summary]]"
names:
  greek: [anacephalaeosis]
  latin: [enumeratio, complexio]
  english: []
description: "A recapitulation of the facts, used especially in the conclusion of a speech."
answers_question: "What is anacephalaeosis, and when does a recap help readers?"
part_of: ["[[figures-of-summary]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[accumulatio]]", "[[symperasma]]", "[[epanodos]]", "[[peroratio]]"]
domain: stable
status: draft
sources:
  - Quintilian 6.1.1-3
  - Sherry (1550) 63
  - Peacham (1577) Q4v
silva_url: https://rhetoric.byu.edu/Figures/A/anacephalaeosis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [anacephalaeosis, recapitulation, summary, enumeratio]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Anacephalaeosis

## What anacephalaeosis is
<!-- type: concept -->

Anacephalaeosis comes from Greek words meaning "back" and "head." Latin writers called it *enumeratio*, and Silva also gives [*complexio*](complexio.md) as a Latin term for it.

It is a recapitulation of the facts: going back over the heads of the argument. It is the plain summary of the [peroratio](../parts-of-an-oration/peroratio.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | an'-a-sef-a-li-o'-sis |
| Greek | anacephalaeosis |
| Latin | enumeratio, complexio |
| English | None recorded |
| Related | [Accumulatio](accumulatio.md), [symperasma](symperasma.md), [epanodos](../figures-of-repetition/epanodos.md), [peroratio](../parts-of-an-oration/peroratio.md) |

## When it works and when it misfires
<!-- type: principle -->

A recap helps when a text is long, technical or heard only once, so readers need the main points restated before acting. In a short text it repeats what readers just saw. It also misfires when the recap slips in a point the body never made, or rewords the findings so loosely that readers cannot match them to the sections they came from.

In reports and audits, put the recap just before the recommendations. Tie each point to the page or section where it was argued, so a reader can check it.

## Example: a recap before the recommendations
<!-- type: example -->

A twelve-page security audit ends with four short lines restating the four findings, each with its page number, before the recommendations. Readers who skipped to the end can see what was found. Readers who read everything can check that nothing was dropped.

Anacephalaeosis is a plain recapitulation of the main points. In a long report, it does real work: it reorients the reader and sets up the recommendations. The four lines take less than a minute to read. In a one-page memo, the same recap would repeat what the reader just finished.

## Machine rhetorics: summary by default
<!-- type: machine-rhetorics -->

Models add anacephalaeosis to texts of any length, which helps long reports and pads short answers. End-of-response summaries are a common pattern in assistant output. A recap should be asked for only when the text is long enough to need one.

**Claim:** Models add anacephalaeosis to texts of any length, which helps long reports and pads short answers.

**Grounds:** End-of-response summaries are a common pattern in assistant output, whether or not the text is long.

The block below applies anacephalaeosis inside a larger prompt that already states the task.

```markdown
## Principle: anacephalaeosis
Add a recap of the main points only if the document is longer than the
length in the Reference section.
- List each point in one line with its location.
- Put the recap before any recommendations.

## Reference: length and points
[Give the document's length and its main points.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "anacephalaeosis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 6.1.1-3 ("anacephalaeosis," "enumeratio"); Sherry (1550) 63; Peacham (1577) Q4v (cited by Silva).
