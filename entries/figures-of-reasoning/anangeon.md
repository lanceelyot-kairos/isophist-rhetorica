---
id: anangeon
title: Anangeon
kind: term
in_set: "[[figures-of-reasoning]]"
names:
  greek: [anangeon]
  latin: []
  english: [the argument from necessity]
description: "Arguing on the basis of inevitability or necessity."
answers_question: "What is anangeon, and when does necessity excuse an act?"
part_of: ["[[figures-of-reasoning]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[pareuresis]]", "[[dicaeologia]]", "[[stasis]]", "[[judicial]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/A/anangeon.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [anangeon, necessity, inevitability, excuse, judicial]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Anangeon

## What anangeon is
<!-- type: concept -->

Anangeon is Greek for "necessary." In English it is called the argument from necessity.

It argues that something had to happen, or has to be done, because there was no real alternative. Silva's example is a defendant's plea: "Yes, I killed him, but it was in self-defense." Silva points to [stasis](../canons-of-rhetoric/stasis.md) theory and [judicial oratory](../branches-of-oratory/judicial.md). In stasis terms, anangeon concedes the fact and disputes its quality, claiming that necessity changes what the act was.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a-nan'-ge-on |
| Greek | anangeon |
| Latin | None recorded |
| English | the argument from necessity |
| Related | [Pareuresis](pareuresis.md), [dicaeologia](../figures-of-refutation/dicaeologia.md), [stasis](../canons-of-rhetoric/stasis.md), [judicial oratory](../branches-of-oratory/judicial.md) |

## When it works and when it misfires
<!-- type: principle -->

Necessity shifts responsibility from choice to circumstance. The argument stands or falls on whether the audience accepts that the alternatives were truly closed. It misfires when a closed alternative turns out to have been open, because then the plea of necessity reads as cover for a choice.

In workplace writing anangeon shows up in release notes, policy changes and incident reports that explain an unpopular decision. Name the alternative that was considered and say why it failed, then tell readers what they can do now.

## Example: a breaking change that had to happen
<!-- type: example -->

A software company drops support for an old API version, and developers are annoyed. The release note argues necessity: "We had to drop support for API version 2. The security patch for the authentication flaw could not be backported to it, and keeping it open would have left every v2 client exposed."

Anangeon argues that something had to be done because there was no real alternative. It persuades here because the alternative is named and closed: backporting was tried and was not possible. The note also gives developers a migration guide and a ninety-day window, which shows the company understands the cost it is imposing.

## Machine rhetorics: loose necessity
<!-- type: machine-rhetorics -->

Generated explanations often claim necessity loosely: "We had no choice but to..." Anangeon persuades only when the closed alternatives are named and the reason they were closed is given.

**Claim:** Generated explanations often claim necessity loosely.

**Grounds:** Anangeon persuades only when the closed alternatives are named.

The block below applies anangeon inside a larger prompt that already states the task.

```markdown
## Principle: anangeon
Explain why the action in the Reference section was necessary by
naming the alternative and why it was not possible.
- State the alternative that was considered.
- Give the specific reason it failed.
- Say what the reader can do now.

## Reference: action and alternative
[Describe the action, the alternative and why it was ruled out.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "anangeon," rhetoric.byu.edu. CC BY 3.0.
- Silva gives a definition and example without listing primary sources.
