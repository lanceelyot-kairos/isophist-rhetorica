---
id: chronographia
title: Chronographia
kind: term
in_set: "[[figures-of-description]]"
names:
  greek: [chronographia, cronographia]
  latin: []
  english: [counterfeit time, description of time]
description: "Vivid description of a particular time, historical or recurring, such as a season."
answers_question: "What is chronographia?"
part_of: ["[[figures-of-description]]", "[[enargia]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[pragmatographia]]", "[[topographia]]", "[[enargia]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) P1v
  - Puttenham (1589) 246
silva_url: https://rhetoric.byu.edu/Figures/C/chronographia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [chronographia, time, season, setting, description]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Chronographia

## What chronographia is
<!-- type: concept -->

Chronographia comes from the Greek *chronos*, "time." It is also spelled cronographia, and Puttenham called it the "counterfait time."

It describes a time: a date in history, an hour of the day, a season. Silva's example is the opening of Longfellow's "Paul Revere's Ride," which fixes the date before telling the story.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | chro-no-graph'-i-a |
| Greek | chronographia, cronographia |
| Latin | None recorded |
| English | counterfeit time, description of time |
| Subject and adjuncts | [Topics of invention](../topics-of-invention/topics-of-invention.md): description lists a subject's attributes, which is the work of this topic |
| Past fact, future fact | [Topics of invention](../topics-of-invention/topics-of-invention.md): chronographia can serve the topic that deals with what has happened or will happen |
| Related | [Pragmatographia](pragmatographia.md), [topographia](topographia.md), [enargia](enargia.md) |

## When it works and when it misfires
<!-- type: principle -->

Setting the time early orients the reader and tells them what kind of account follows. A date alone is a fact. Chronographia adds what that time was like. The figure misfires when the description is only mood, with weather and light that change nothing in the account that follows.

In workplace writing chronographia belongs at the top of incident reports, timelines and project histories. Say what the time meant for the people involved, such as who was on shift or which deadline was close, so the reader can see why events went as they did.

## Example: a time that explains the error
<!-- type: example -->

An incident timeline for a bad deployment could start with the error. It starts with the time instead: "It was 4:40 on a Friday, twenty minutes before the weekend deploy freeze, with half the team already offline and the on-call engineer driving home."

The chronographia is not atmosphere. It explains why a configuration error went unnoticed for three hours: the people who would have caught it were not at their desks, and the rush to beat the freeze skipped the second review. The fix the team adopts follows from the description of the time. Deploys after 3 p.m. on Fridays now need a second reviewer who is on call for the weekend.

## Machine rhetorics: time without dates
<!-- type: machine-rhetorics -->

Generated text often gestures at time ("in today's fast-paced world," "in recent years") without fixing it. Chronographia asks for a particular time and what that time meant for the people in it, which a model can only supply if the writer does.

**Claim:** Generated text often gestures at time without fixing it.

**Grounds:** Vague temporal openers are common in content writing. Chronographia asks for a particular time, which a model can only supply if the writer does.

The block below applies chronographia inside a larger prompt that already states the task.

```markdown
## Principle: chronographia
Describe the time in the Reference section and what it meant for the
people involved.
- Give the exact time and day.
- Say what that time meant: who was present, what deadline was near.
- Do not use vague openers such as "in today's world."

## Reference: time and context
[Give the date, time and the circumstances of that moment.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "chronographia," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) P1v; Puttenham (1589) 246 ("cronographia," "counterfait time") (cited by Silva). Longfellow, "Paul Revere's Ride," quoted as Silva's example.
