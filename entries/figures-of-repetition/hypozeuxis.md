---
id: hypozeuxis
title: Hypozeuxis
kind: term
in_set: "[[figures-of-repetition]]"
names:
  greek: [hypozeuxis]
  latin: []
  english: [the substitute]
description: "A construction in which every clause has its own subject and verb; the opposite of zeugma."
answers_question: "What is hypozeuxis, and when should each clause get its own verb?"
groups: [idea]
part_of: ["[[figures-of-repetition]]"]
precedes: []
follows: []
opposes: ["[[zeugma]]"]
contrasts_with: ["[[diazeugma]]"]
prepares_for: []
employs: []
related: ["[[isocolon]]"]
domain: stable
status: draft
sources:
  - Isidore 1.36.4
  - Mosellanus a5r
  - Peacham (1577) K3r
  - Puttenham (1589) 177
silva_url: https://rhetoric.byu.edu/Figures/H/hypozeuxis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [hypozeuxis, zeugma, verbs, clauses, parallelism]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Hypozeuxis

## What hypozeuxis is
<!-- type: concept -->

Hypozeuxis gives every clause its own verb, where [zeugma](../figures-of-division/zeugma.md) would let one verb serve them all. The name joins Greek words for "slightly" and "yoke," and Puttenham called it "the substitute." A sentence such as "the designers sketched, the engineers estimated and the managers worried" is hypozeuxis: three subjects, three verbs.

It sits close to [diazeugma](diazeugma.md), which gives one subject several verbs. Silva also lists hypozeuxis among the figures of division and the grammatical schemes.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | hyp-o-zook'-sis |
| Greek | hypozeuxis |
| Latin | None recorded |
| English | the substitute |
| Group | Repetition of ideas |
| Related figures | [Zeugma](../figures-of-division/zeugma.md), [diazeugma](diazeugma.md), [isocolon](isocolon.md) |

> [!note] For Lance
> No reason is given for the `related` link to [isocolon](isocolon.md). Keep it and say why, or remove it?

## When it works and when it misfires
<!-- type: principle -->

Hypozeuxis is clear and fair: each actor gets an action of its own, so nobody is lumped together. Its cost is length. Where the verbs are the same, zeugma is shorter; where they differ, hypozeuxis is the only accurate choice.

## Example: every actor gets its own verb
<!-- type: example -->

A program manager writes a meeting summary: "Legal approved the contract, finance flagged the payment terms, and procurement asked for a second quote." Each group gets its own verb, so readers know exactly who did what.

Hypozeuxis gives every clause its own verb where zeugma would let one verb serve all. In a meeting summary, that matters: a single verb ("the teams reviewed the contract") would hide that finance raised a concern and procurement made a request. The vendor reads the summary and knows the next step is a second quote and a conversation with finance.

## Machine rhetorics: who did what
<!-- type: machine-rhetorics -->

Generated meeting summaries tend to merge actors under one verb, "the teams discussed the contract," which loses who did what. Asking for one verb per actor restores the information readers need to act.

**Claim:** Generated meeting summaries tend to merge actors under one verb, which loses who did what.

**Grounds:** Merged summaries hide which group raised which concern or made which decision.

The block below applies hypozeuxis inside a larger prompt that already states the task.

```markdown
## Principle: hypozeuxis
Give each actor in the Reference section its own clause and its own
verb.
- Name the actor first.
- Use a verb that says exactly what they did.

## Reference: actors and actions
[List each actor and what they did.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "hypozeuxis," rhetoric.byu.edu. CC BY 3.0.
- Isidore 1.36.4; Mosellanus a5r; Peacham (1577) K3r; Puttenham (1589) 177 (cited by Silva).
