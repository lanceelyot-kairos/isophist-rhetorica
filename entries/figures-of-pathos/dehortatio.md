---
id: dehortatio
title: Dehortatio
kind: term
in_set: "[[figures-of-pathos]]"
names:
  greek: []
  latin: [dehortatio]
  english: [dissuasion]
description: "Dissuasion: urging an audience not to do something."
answers_question: "What is dehortatio?"
part_of: ["[[figures-of-pathos]]"]
precedes: []
follows: []
opposes: ["[[adhortatio]]"]
prepares_for: []
employs: []
related: ["[[apagoresis]]", "[[paraenesis]]", "[[deliberative]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) L1v
silva_url: https://rhetoric.byu.edu/Figures/D/dehortatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [dehortatio, dissuasion, deliberative]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Dehortatio

## What dehortatio is
<!-- type: concept -->

Dehortatio is Latin for "dissuasion," which is also its English name.

It urges an audience not to do something. Silva gives only the one-word definition, relates it to [adhortatio](adhortatio.md) (exhortation) and points to [deliberative oratory](../branches-of-oratory/deliberative.md), the branch that argues for or against a future course of action. Dehortatio is half of the deliberative pair, and it usually works by showing the harm, the dishonor or the impossibility of what is proposed.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | de-hor-ta'-ti-o |
| Greek | None recorded |
| Latin | dehortatio |
| English | dissuasion |
| Related | [Apagoresis](apagoresis.md), [paraenesis](paraenesis.md), [deliberative oratory](../branches-of-oratory/deliberative.md) |

## When it works and when it misfires
<!-- type: principle -->

Dissuasion has an easier job than exhortation, since doing nothing is usually the safer default. It works best when it offers an alternative, so the audience is not left choosing between a bad plan and none. It misfires when it piles up objections without weighing them, and readers cannot tell which one matters.

In a design review or a reply to a proposal, lead with the strongest reason against the plan and then offer the alternative. A smaller first step often serves, since it lets the person who proposed the plan keep the goal.

## Example: dissuasion with one decisive reason
<!-- type: example -->

An architect writes to the engineering director, who wants to rewrite the billing service: "Please don't rewrite the billing service this quarter. The current one is ugly but correct, and the rewrite would land in the middle of tax season, when we process 40 percent of the year's invoices."

Dehortatio urges against an action. This one persuades through the one harm that matters most, timing, and concedes the strongest point on the other side: the code is ugly. The director agrees to schedule the rewrite for the following quarter. A list of ten risks would have been easier to argue with than one decisive reason.

## Machine rhetorics: risks without weight
<!-- type: machine-rhetorics -->

Asked to argue against a plan, models tend to list risks without weighing them: technical debt, team capacity, unknown dependencies, potential delays. Dehortatio persuades through the one harm that matters most, which the writer has to identify.

**Claim:** Asked to argue against a plan, models tend to list risks without weighing them.

**Grounds:** Dehortatio persuades through the one harm that matters most, not through a list.

The block below applies dehortatio inside a larger prompt that already states the task.

```markdown
## Principle: dehortatio
Urge the reader not to take the action in the Reference section, using
the single most important reason.
- Concede the strongest point on the other side.
- Give the one harm that decides it, with a fact.
- Suggest when or how the action could be taken instead.

## Reference: action and harm
[Describe the action and the most important harm.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "dehortatio," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) L1v (cited by Silva).
