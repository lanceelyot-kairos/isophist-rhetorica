---
id: syllogismus
title: Syllogismus
kind: term
in_set: "[[figures-of-reasoning]]"
names:
  greek: [syllogismus, syllogismos]
  latin: []
  english: [omission of the conclusion]
description: "A remark or image that leaves the audience to draw an obvious conclusion."
answers_question: "What is syllogismus, and how does it differ from a formal syllogism?"
part_of: ["[[figures-of-reasoning]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enthymeme]]", "[[aposiopesis]]"]
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.34
  - Quintilian 5.14.24
silva_url: https://rhetoric.byu.edu/Figures/S/syllogismus.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [syllogismus, implication, image, unstated conclusion]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Syllogismus

## What syllogismus is
<!-- type: concept -->

Syllogismus comes from the Greek *syn*, "together," and *logos*, "reasoning." It is also spelled syllogismos, and in English it is called omission of the conclusion.

It offers a remark or an image and leaves the audience to draw the obvious conclusion. It is like an [enthymeme](enthymeme.md) but more compact, and it often relies on an image. It should not be confused with the syllogism of formal logic. Silva's examples include pointing at a man's yellowed fingertips to settle whether he smokes.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | syl-lo-gis'-mus |
| Greek | syllogismus, syllogismos |
| Latin | None recorded |
| English | omission of the conclusion |
| Related | [Enthymeme](enthymeme.md), [aposiopesis](../figures-of-pathos/aposiopesis.md) |

## When it works and when it misfires
<!-- type: principle -->

Letting the audience draw the conclusion makes it theirs, and it is harder to dispute an image than a claim. The figure misfires when the conclusion is less obvious than the writer thinks, and the audience draws a different one.

In workplace writing syllogismus works on slides, dashboards and one-page summaries, where a single annotated chart can carry the point. Show the image to someone outside the project first, to see whether they draw the conclusion you intend.

## Example: an image that draws its own conclusion
<!-- type: example -->

A proposal to restore a retry queue includes one slide: the error-rate graph for the past month, with a single annotation pointing to a spike: "the day we turned off the retry queue." No conclusion is stated. The spike beside the annotation makes it.

Syllogismus offers an image or remark and leaves the audience to draw the obvious conclusion. It persuades because the audience draws the conclusion themselves, which makes it theirs. The slide gets the queue restored in one meeting. A slide that said "Turning off the retry queue caused a 400 percent spike in errors" would have been just as accurate and less persuasive.

## Machine rhetorics: saying everything
<!-- type: machine-rhetorics -->

Generated text rarely uses syllogismus, because it tends to state every conclusion. Explicitness is rewarded in assistant-style output. A writer who wants the audience to draw the conclusion has to ask for the conclusion to be left out.

**Claim:** Generated text rarely uses syllogismus, because it tends to state every conclusion.

**Grounds:** Explicitness is rewarded in assistant-style output.

The block below applies syllogismus inside a larger prompt that already states the task.

```markdown
## Principle: syllogismus
Present the evidence in the Reference section with one short
annotation, and do not state the conclusion.
- Choose the single most telling piece of evidence.
- Keep the annotation to a few words.

## Reference: evidence
[Describe the evidence and the conclusion the audience should draw.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "syllogismus," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.34; Quintilian 5.14.24 (cited by Silva).
