---
id: prolepsis
title: Prolepsis
kind: term
in_set: "[[figures-of-time]]"
names:
  greek: [prolepsis]
  latin: [prolepsie]
  english: [anticipation, the propounder]
description: "Speaking of something in the future as though it were already done or existing."
answers_question: "What is prolepsis, and what does treating the future as present accomplish?"
part_of: ["[[figures-of-time]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[procatalepsis]]", "[[ampliatio]]", "[[enallage]]"]
domain: stable
status: draft
sources:
  - Quintilian 9.2.16-17
  - Mosellanus a4r
silva_url: https://rhetoric.byu.edu/Figures/P/prolepsis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [prolepsis, anticipation, future as present, figure of time]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Prolepsis

## What prolepsis is
<!-- type: concept -->

Prolepsis comes from the Greek for "a preconception." Its Latin name is *prolepsie*, and its English names are anticipation and the propounder.

It is a figure of anticipation. Silva gives it two senses. The first is a synonym for [procatalepsis](../figures-of-refutation/procatalepsis.md), anticipating and answering an objection, which this collection files under that name.

The second, filed here, speaks of something future as already done or existing: "Oh, I am a dead man!" refers less to the present moment than to what is about to happen. Silva's scriptural example says of Christ's final victory, "Thou hast put all things in subjection under his feet" (Hebrews 2:8).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | pro-lep'-sis |
| Greek | prolepsis |
| Latin | prolepsie |
| English | anticipation, the propounder |
| Related | [Procatalepsis](../figures-of-refutation/procatalepsis.md), [ampliatio](ampliatio.md), [enallage](../figures-of-grammar/enallage.md) |

## When it works and when it misfires
<!-- type: principle -->

Speaking of the future as present makes an outcome feel certain, which can rally an audience or overstate a plan. The figure is honest when the speaker has grounds for that certainty and misleading when the past tense hides a forecast. Readers act on tense, so a plan described as finished can lead them to rely on something that does not exist yet.

In launch memos, roadmaps and proposals, state the goal in the future tense with its date first. After that, a short present-tense picture of the finished state can help readers commit to it.

## Example: describing the future as if present
<!-- type: example -->

A documentation lead writes a launch memo for a new content governance program: "By March, every support article will have an owner and a review date." Then the memo shifts tense: "Customers find current answers. Agents stop sending outdated links."

Prolepsis, in this sense, describes a future state as if it were already present. The shift helps readers picture the goal and commit to it. It works here because the memo first states the goal in the future tense with a date, so no reader mistakes the vision for a description of today.

## Machine rhetorics: future features in present tense
<!-- type: machine-rhetorics -->

Models tend to describe intended features in the present tense when asked for marketing or announcement copy. That can mislead readers into thinking a feature exists. The future state should be marked as future before any shift to the present.

**Claim:** Models tend to describe intended features in the present tense when asked for marketing or announcement copy.

**Grounds:** Present-tense descriptions of planned features can mislead readers about what exists now.

The block below applies prolepsis inside a larger prompt that already states the task.

```markdown
## Principle: prolepsis
State the goal in the Reference section in the future tense with a
date before describing it in the present tense.
- Mark clearly what exists now and what is planned.
- Use the present tense for the future state only after the date is
  given.

## Reference: goal
[State the goal, its date and what exists now.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "prolepsis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 9.2.16-17 (sense 1); Mosellanus a4r (cited by Silva).
