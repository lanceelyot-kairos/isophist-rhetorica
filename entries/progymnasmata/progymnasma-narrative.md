---
id: progymnasma-narrative
title: Narrative
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [diegema]
  latin: [narratio]
  english: [narrative, narration]
description: The second progymnasma, in which a student retells an event, true or invented, so that the facts are clear.
answers_question: What was the narrative exercise, and how does it prepare a writer for the narration of a speech?
position: 2
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-chreia]]"]
follows: ["[[progymnasma-fable]]"]
opposes: []
prepares_for: ["[[narratio]]"]
employs: []
related: ["[[progymnasma-thesis]]"]
domain: stable
status: draft
sources:
  - Quintilian, Institutio Oratoria 2.4.2, 2.4.15
  - Rhetorica ad Herennium 1.8.12-13
  - Aelius Theon, Progymnasmata, on narrative
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Narration.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [narrative, narratio, clarity, progymnasmata]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Narrative

## What the narrative exercise is
<!-- type: concept -->

The narrative exercise is *diegema* in Greek and *narratio* in Priscian's Latin. In English it is narrative or narration.

In it a student took a story from the poets or historians and retold it in their own words, aiming above all at clear facts. Quintilian counts retelling among the first things a young student should do, and he describes variations: telling a story from the end back to the start, or from the middle in either direction.

The exercise matters for what follows it. Several later progymnasmata need a short account inside them, and a full speech needs a [narratio](../parts-of-an-oration/narratio.md), the part that sets out the facts of the case before the argument begins.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | diegema |
| Latin | narratio (Priscian) |
| English | narrative, narration |
| Set and position | [Progymnasmata](progymnasmata.md), 2 of 14 |
| Previous and next | [Fable](progymnasma-fable.md), [chreia](progymnasma-chreia.md) |
| Prepares for | [Narratio](../parts-of-an-oration/narratio.md), the statement of facts in a speech |
| The six elements | who acted, what was done, when, where, how, why |

## How to write a narrative
<!-- type: task -->

1. Choose an event, from history, the news or your own work.
2. Answer the six questions in notes: who acted, what was done, when, where, how and why.
3. Decide the order. Chronological is the default. Starting at the end or the middle is a deliberate choice with a reason.
4. Write the account plainly, one fact per sentence where you can.
5. Check that a reader who knows nothing of the event could answer all six questions from your text alone.

## When it works and when it misfires
<!-- type: principle -->

Theon names three qualities a narrative should have: clarity, conciseness and credibility. They still make a good test.

A clear account leaves no doubt about who did what. A concise one includes only what the reader needs for what comes next. A credible one gives causes and circumstances that fit.

The exercise misfires when the writer argues inside the account. Facts arranged to persuade are the job of the speech's later parts. The narrative should let a reader follow events before deciding what they mean.

## Example: an incident summary
<!-- type: example -->

> On Tuesday afternoon the help center returned error pages for about forty minutes. A configuration change, made by the platform team during routine maintenance, removed the redirect rules for older article addresses. Readers following links from support emails hit dead pages. The team restored the rules once the first reports came in and has added a check that blocks the same change.

Each of the six questions has an answer in that paragraph. The account saves its judgment (what should change) for later.

## Machine rhetorics: accounts a machine can reuse
<!-- type: machine-rhetorics -->

A help center's incident summaries are stored in a knowledge base that an internal assistant draws on. Summaries written as stories ("It was a hectic afternoon...") are hard for the assistant to use. It cannot tell when, what or who. Summaries that answer the narrative exercise's six questions in plain sentences are retrieved and quoted accurately.

**Claim:** A narrative that answers the six questions explicitly is easier for retrieval systems to split, store and cite than one that leaves them implied.

**Grounds:** Who, when and where correspond to fields that structured content and schema.org already define (agent, date, location). Stated outright, they survive when a passage is cut out of its document and served on its own.

The block below applies narrative inside a larger prompt that already states the task.

```markdown
## Principle: narrative
Retell the event in the Reference section so that it answers who,
what, when, where, how and why, in clear sentences.
- Put the facts in the order they happened.
- Answer each question explicitly.
- Add no interpretation.

## Reference: event
[Paste the notes or logs about what happened.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: narrative," rhetoric.byu.edu. CC BY 3.0.
- Quintilian, *Institutio Oratoria* 2.4.2 and 2.4.15; *Rhetorica ad Herennium* 1.8.12-13 (both cited by Silva).
- Theon, *Progymnasmata*, on narrative, for the virtues of clarity, conciseness and credibility. Translation in Kennedy, *Progymnasmata* (2003).
