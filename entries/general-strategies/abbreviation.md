---
id: abbreviation
title: Abbreviation
kind: term
in_set: "[[general-strategies]]"
names:
  greek: []
  latin: []
  english: [abbreviation, condensing, epitome]
description: "The general strategy of condensing a subject, companion to amplification and a standard exercise in imitation."
answers_question: "What is abbreviation as a rhetorical strategy, and how was it practiced?"
part_of: ["[[general-strategies]]"]
precedes: []
follows: []
opposes: ["[[amplification]]"]
prepares_for: []
employs: []
related: ["[[subtraction]]", "[[rhetorical-exercises]]", "[[imitation]]", "[[copia]]", "[[brachylogia]]"]
domain: stable
status: draft
sources:
  - Hermogenes, Progymnasmata
  - Erasmus, De copia
silva_url: https://rhetoric.byu.edu/General_Rhetorical_Strategies/Abbreviation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [abbreviation, condensing, epitome, summary, general strategies]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Abbreviation

## What abbreviation is
<!-- type: concept -->

Abbreviation is also called condensing. The exercise of boiling a passage down to a pithy summary was called epitome (see [rhetorical exercises](../rhetorical-pedagogy/rhetorical-exercises.md)).

It is the general strategy of condensing, the companion to [amplification](amplification.md). Both were used in [rhetorical pedagogy](../rhetorical-pedagogy/rhetorical-pedagogy.md) to make students adept at handling form and content (see [copia](../rhetorical-pedagogy/copia.md)). Hermogenes recommended amplifying and abbreviating literary models in his [progymnasmata](../progymnasmata/progymnasmata.md), which ties abbreviation closely to [imitation](../rhetorical-pedagogy/imitation.md).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | None recorded |
| English | abbreviation, condensing, epitome |
| Figures of abbreviation | [Meiosis](../figures-of-definition/meiosis.md), [antanagoge](../figures-of-refutation/antanagoge.md) |
| Related | [Subtraction](subtraction.md), [brachylogia](../figures-of-omission/brachylogia.md) |
| Related | [Subtraction](subtraction.md), [rhetorical exercises](../rhetorical-pedagogy/rhetorical-exercises.md), [imitation](../rhetorical-pedagogy/imitation.md), [copia](../rhetorical-pedagogy/copia.md), [brachylogia](../figures-of-omission/brachylogia.md) |

## How to use abbreviation
<!-- type: task -->

1. Read the passage and state its main claim in one sentence.
2. Keep only what that claim needs: the evidence and any condition that changes it.
3. Cut the rest, then check that a reader of the short version would act as a reader of the long one would.

## When it works and when it misfires
<!-- type: principle -->

Abbreviation tests whether the writer knows what matters. It fails when it drops the condition or exception that changes the meaning. It also fails when it keeps the right facts but strips the context a reader needs to act on them.

In professional writing abbreviation produces status lines and executive summaries. Start from the questions the reader will ask first, keep the facts that answer them, and link to the full version.

## Example: an incident report condensed to one line
<!-- type: example -->

A four-paragraph incident report becomes one line for the status page: "Logins failed for some users from 9:10 to 9:40 ET. Fixed, no data lost." Abbreviation condenses the content to what a status-page reader needs: what broke, when, whether it is fixed and whether anything was lost.

The full report stays linked for anyone who wants the cause and the follow-up work. Abbreviation is a skill: deciding which facts survive the cut. The writer kept the time window and the data reassurance because those are the questions customers ask first, and cut the cause because customers rarely need it on the status page.

## Machine rhetorics: abbreviation and summary
<!-- type: machine-rhetorics -->

Summarization is the most common request made of language models, and it is abbreviation in the classical sense. The skill is choosing what survives. A summary prompt that names the reader and the questions they will ask produces a better abbreviation than "summarize this."

**Claim:** Summarization is the most common request made of language models, and it is abbreviation in the classical sense.

**Grounds:** Choosing what survives the cut is the skill, and a model needs to know the reader to choose well.

The block below applies abbreviation inside a larger prompt that already states the task.

```markdown
## Principle: abbreviation
Condense the text in the Reference section to one line for the named
reader, keeping only the facts that reader needs.
- Name what broke, when, whether it is fixed and any impact.
- Leave out causes unless the reader needs them.

## Reference: text and reader
[Paste the full text and describe the reader.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Abbreviation," rhetoric.byu.edu. CC BY 3.0.
