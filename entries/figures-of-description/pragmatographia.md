---
id: pragmatographia
title: Pragmatographia
kind: term
in_set: "[[figures-of-description]]"
names:
  greek: [pragmatographia]
  latin: []
  english: [counterfeit action, description of actions]
description: "The description of an action, such as a battle, feast, wedding or burial."
answers_question: "What is pragmatographia, and why does drama rely on it?"
part_of: ["[[figures-of-description]]", "[[enargia]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[chronographia]]", "[[progymnasma-narrative]]", "[[enargia]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) O4v
  - Puttenham (1589) 246
silva_url: https://rhetoric.byu.edu/Figures/P/pragmatographia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [pragmatographia, action, event, report, description]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Pragmatographia

## What pragmatographia is
<!-- type: concept -->

Pragmatographia comes from the Greek *pragma*, "a thing done." In English it is also called counterfeit action or description of actions.

It describes an action or event. Drama uses it to report what happened offstage. Silva's example is Horatio telling Hamlet how the ghost appeared on the watch: who saw it, when, how it moved, and what the witnesses did.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | prag-ma-to-gra'-fi-a |
| Greek | pragmatographia |
| Latin | None recorded |
| English | counterfeit action, description of actions |
| Related | [Chronographia](chronographia.md), [narrative](../progymnasmata/progymnasma-narrative.md), [enargia](enargia.md) |

## When it works and when it misfires
<!-- type: principle -->

Describing an action persuades when it gives the sequence clearly and includes the witnesses' reactions, which tell the audience how to take it. It misfires when the order of events is confused, or when the writer jumps to a verdict and the reader gets a conclusion in place of the events.

In workplace writing pragmatographia is the core of bug reports, incident timelines and witness statements. Give each step in order, with times where you have them, and note anything that varied between attempts.

## Example: a bug report written as a witness
<!-- type: example -->

A user files a bug report about lost data. The first report said "Saving doesn't work." The developer asks for more, and the second report is pragmatographia: "I clicked Save at about 3:15. The spinner ran for about ten seconds. Then the form cleared and showed no error message. When I reopened the record from the list, none of my changes were there. This happened twice. The third time, with fewer fields filled in, it saved."

The description gives the action step by step, as a witness would, including timing and the one variation that worked. The developer reproduces the bug in five minutes: a timeout on large forms that failed silently.

## Machine rhetorics: reconstructed events
<!-- type: machine-rhetorics -->

A model asked to describe an event it did not witness, such as a meeting from partial notes, will produce a plausible sequence that may not match what happened. Pragmatographia from a model is reconstruction, so for incident reports and meeting notes, the source of each step should be traceable.

**Claim:** A model asked to describe an event it did not witness will produce a plausible sequence that may not match what happened.

**Grounds:** Pragmatographia from a model is reconstruction, so for incident reports and meeting notes, the source of each step should be traceable.

The block below applies pragmatographia inside a larger prompt that already states the task.

```markdown
## Principle: pragmatographia
Describe the event step by step, using only the observations in the
Reference section.
- Keep the order of events as observed.
- Give times where known.
- Where the record is incomplete, say so instead of filling the gap.

## Reference: observations
[Paste the notes, logs or witness accounts.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "pragmatographia," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) O4v; Puttenham (1589) 246 ("counterfait action") (cited by Silva). Shakespeare, *Hamlet* 1.2, quoted as Silva's example.
