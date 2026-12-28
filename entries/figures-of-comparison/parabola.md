---
id: parabola
title: Parabola
kind: term
in_set: "[[figures-of-comparison]]"
names:
  greek: [parabola, parabole]
  latin: [similitudo]
  english: [parable, similitude, resemblance mystical]
description: "An explicit parallel between two essentially unlike things, especially with a moral or teaching purpose."
answers_question: "What is parabola, and how does a parable teach?"
part_of: ["[[figures-of-comparison]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[homoeosis]]", "[[metaphor]]", "[[simile]]", "[[allegory]]", "[[paradigma]]", "[[icon]]"]
domain: stable
status: draft
sources:
  - Bede 618
  - Sherry (1550) 90
  - Peacham (1577) U2r
silva_url: https://rhetoric.byu.edu/Figures/P/parabola.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [parabola, parable, similitude, comparison]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Parabola

## What parabola is
<!-- type: concept -->

Parabola comes from the Greek *para*, "beside," and *ballein*, "to throw." It is the parable, called *similitudo* in Latin and also known in English as similitude or "resemblance mystical."

It explicitly draws a parallel between two essentially unlike things, especially for a moral or teaching purpose. Silva notes that it can be treated as a kind of [metaphor](metaphor.md), [simile](simile.md) or, in a narrow sense, [allegory](../figures-of-obscuring/allegory.md). Bede counts it with [paradigma](paradigma.md) and [icon](../figures-of-description/icon.md) as a kind of [homoeosis](homoeosis.md). Aristotle distinguishes the parable, an invented comparison, from the historical example.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | par-ab'-o-la |
| Greek | parabola, parabole |
| Latin | similitudo |
| English | parable, similitude, resemblance mystical |
| Related | [Homoeosis](homoeosis.md), [metaphor](metaphor.md), [simile](simile.md), [allegory](../figures-of-obscuring/allegory.md), [paradigma](paradigma.md), [icon](../figures-of-description/icon.md) |

## When it works and when it misfires
<!-- type: principle -->

A parable lets an audience reach a conclusion about something close to them by first judging something distant. By the time they see the parallel, they have already agreed. The figure misfires when the parallel is announced before the story ends. It also fails when the distant case differs from the near one in a way the audience spots, because then they can reject both.

At work a parable suits a talk or a kickoff where the audience is likely to resist a direct point. Keep the story short, and let it finish before you turn to the team's own situation.

## Example: a parable told before the point
<!-- type: example -->

A senior engineer gives a talk on technical debt. It opens with a story: a farmer who skipped rotating fields because the harvest deadline was always close, planting the same crop in the same soil year after year. The yields held for a while, then fell, until one spring the field gave almost nothing, and the farmer had to leave it fallow for two seasons.

Only then does the speaker turn to the team's backlog and its two years of postponed refactoring. The audience has already made the connection, which is how parabola persuades: through delayed recognition. Spelling out the parallel before the story ends would have turned it into an illustration of a point the audience had not yet accepted.

## Machine rhetorics: the moral stated too early
<!-- type: machine-rhetorics -->

A model asked for a parable about technical debt tends to state the parallel in the first or second sentence ("Just like technical debt, the farmer..."). That removes the step that persuades. A parable prompt has to ask for the story to stand alone until its end.

**Claim:** Generated parables tend to state their moral too early or too plainly.

**Grounds:** Parabola works through the audience's delayed recognition. Spelling out the parallel at once removes the step that persuades.

The block below applies parabola inside a larger prompt that already states the task.

```markdown
## Principle: parabola
Tell a short parable from an unlike field that parallels the situation
in the Reference section.
- Do not mention the real situation until the story is finished.
- End with one sentence that turns to the real situation.

## Reference: situation
[Describe the situation the parable should parallel.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "parabola," rhetoric.byu.edu. CC BY 3.0.
- Bede 618; Sherry (1550) 90 ("parabole," "similitude"); Peacham (1577) U2r (cited by Silva).
