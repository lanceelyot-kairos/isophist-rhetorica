---
id: aetiologia
title: Aetiologia
kind: term
in_set: "[[figures-of-reasoning]]"
names:
  greek: [aetiologia, etiologia, apodeixis]
  latin: [redditio causae, ratiocinatio]
  english: [etiology, the reason rend, the tell cause, cause shown]
description: "Giving a cause or reason for a statement, often in a brief explanatory clause."
answers_question: "What is aetiologia, and why does a reason make a claim more persuasive?"
part_of: ["[[figures-of-reasoning]]", "[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enthymeme]]", "[[ratiocinatio]]", "[[prosapodosis]]", "[[proecthesis]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.16.23-24
  - Peacham (1577) S4r
  - Puttenham (1589) 236
  - Day (1599) 95
silva_url: https://rhetoric.byu.edu/Figures/A/aetiologia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [aetiologia, cause, reason, because]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Aetiologia

## What aetiologia is
<!-- type: concept -->

Aetiologia comes from the Greek *aitia*, "cause," and *logos*. It is also spelled etiologia, and its other Greek name is apodeixis. Its Latin names are *redditio causae* and *ratiocinatio*. Puttenham called it "the reason rend" and "the tell cause."

It attributes a cause to a statement, often in a short explanatory clause: "I do not mistrust the judges, for they are just." It is the simplest figure of reasoning and the base of the [enthymeme](enthymeme.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ae-ti-o-log'-i-a |
| Greek | aetiologia, etiologia, apodeixis |
| Latin | redditio causae, ratiocinatio |
| English | etiology, the reason rend, the tell cause, cause shown |
| Related | [Enthymeme](enthymeme.md), [ratiocinatio](ratiocinatio.md), [prosapodosis](prosapodosis.md), [proecthesis](proecthesis.md) |

> [!note] For Lance
> Silva lists ratiocinatio among aetiologia's Latin names but also gives ratiocinatio its own page with a distinct sense (reasoning by asking and answering). Both are kept as entries.

## When it works and when it misfires
<!-- type: principle -->

A claim with a reason is more persuasive than a bare claim, even when the reason is thin. That makes aetiologia powerful and easy to abuse: a reason that sounds like a reason may not be one. The figure misfires when the "because" clause only restates the claim, or names a cause the reader can see does not hold.

In workplace writing aetiologia belongs in code reviews, recommendations and change requests. Put a short reason beside each request, and check that it adds a fact the request did not already contain.

## Example: a suggestion that carries its reason
<!-- type: example -->

A senior engineer leaves a code review comment: "Let's move this query out of the loop, since it runs once per row and the table has fifty thousand rows." The suggestion carries its own justification in a short clause.

Aetiologia attributes a cause to a statement. In a code review, it turns a request into something the author can evaluate and learn from. The junior developer moves the query and, in the next pull request, catches a similar loop without being told. A comment without the reason, "move this out of the loop," would have been followed and not understood.

## Machine rhetorics: "because" as filler
<!-- type: machine-rhetorics -->

Generated text often attaches reasons that restate the claim: "This is important because it matters to users." The form of aetiologia is there. The cause is missing. A real reason adds a fact the claim did not contain.

**Claim:** Generated text often attaches reasons that restate the claim.

**Grounds:** The form of aetiologia is there, but the "because" clause adds no new fact.

The block below applies aetiologia inside a larger prompt that already states the task.

```markdown
## Principle: aetiologia
Give each recommendation a short reason that adds a fact from the
Reference section.
- Put the reason in the same sentence.
- Check that the reason is not a restatement of the claim.

## Reference: recommendations and facts
[List each recommendation and the fact that justifies it.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "aetiologia," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.16.23-24 ("ratiocinatio"); Peacham (1577) S4r; Puttenham (1589) 236 ("etiologia," "the reason rend," "the tell cause"); Day (1599) 95 (cited by Silva).
