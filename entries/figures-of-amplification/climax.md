---
id: climax
title: Climax
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: [climax, klimax, clymax]
  latin: [gradatio, incrementum]
  english: [the marching figure, gradation]
description: "Arranging words, phrases or clauses in order of increasing importance; more narrowly, linking clauses by repeating the last word of one at the start of the next."
answers_question: "What is climax as a figure, and how does it relate to anadiplosis?"
part_of: ["[[figures-of-amplification]]", "[[figures-of-balance]]"]
precedes: []
follows: []
opposes: ["[[catacosmesis]]"]
prepares_for: []
employs: []
related: ["[[anadiplosis]]", "[[auxesis]]", "[[isocolon]]", "[[congeries]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.25.34 (gradatio)
  - Melanchthon, Institutiones Rhetoricae d1r-v
  - Sherry (1550) 58
  - Peacham (1577) Q2v-Q3r
  - Fraunce (1588) 1.17-18
  - Puttenham (1589) 217
silva_url: https://rhetoric.byu.edu/Figures/C/climax.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [climax, gradatio, gradation, anadiplosis, build]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Climax

## What climax is
<!-- type: concept -->

Climax comes from the Greek for "ladder." Its Latin names are *gradatio* and *incrementum*, and in English it is called gradation. Puttenham called it "the marching figure."

It arranges words, phrases or clauses in order of increasing importance, often in parallel structure. In its narrower sense it repeats the last word of one clause at the start of the next, through several clauses, which makes it a chain of [anadiplosis](../figures-of-repetition/anadiplosis.md): "tribulation worketh patience; and patience trial; and trial hope." Silva files it with the [figures of amplification](figures-of-amplification.md), [balance](../figures-of-balance/figures-of-balance.md) and [parallelism](../figures-of-parallelism/figures-of-parallelism.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | cli'-max |
| Greek | climax, klimax, clymax |
| Latin | gradatio, incrementum |
| English | the marching figure, gradation |
| Related | [Anadiplosis](../figures-of-repetition/anadiplosis.md), [auxesis](auxesis.md), [isocolon](../figures-of-repetition/isocolon.md), [congeries](../figures-of-pathos/congeries.md) |

## When it works and when it misfires
<!-- type: principle -->

The ladder works because the reader can feel each rung. The last item must be the strongest, or the figure collapses into anticlimax, which is sometimes the joke and usually the mistake. It also stalls when two rungs carry the same weight, so the reader stops feeling the climb partway up.

In a funding request or business case, climax lets the reader check each step of the arithmetic before reaching the figure the decision depends on. Put that figure last and make each earlier rung lead to it.

## Example: a pitch that climbs a ladder
<!-- type: example -->

A documentation lead asks for funding for a content reuse tool. The pitch could list benefits in any order. It climbs instead: "The tool saves each writer an hour a week. Across the team, that is a full day each month. Across the company's four documentation teams, it is the equivalent of a full position every year, for a license that costs a third of one salary."

Each clause takes the figure from the one before and scales it up, in parallel form, and the last rung is the one the budget committee cares about. The climb does two jobs: it lets the listener check the arithmetic step by step, and it lands the strongest point last, where it stays. The same facts in a bullet list, ordered as they occurred to the writer, would have put the full position in the middle.

## Machine rhetorics: the misordered list
<!-- type: machine-rhetorics -->

A model asked for "the benefits of a content reuse tool" returns five bullets: consistency, faster updates, cost savings, better translation, happier writers. The strongest point for this audience sits third. Asking the model to order benefits by their weight for the budget committee, strongest last, and to connect each to the one before, turns the list into a climax.

**Claim:** Generated lists are often ordered by the sequence in which ideas occurred, not by force, which wastes the climax a list could have.

**Grounds:** Reordering a list so the strongest item comes last is one of the simplest revisions to ask a model for, and one of the easiest to check.

The block below applies climax inside a larger prompt that already states the task.

```markdown
## Principle: climax
Arrange the points in the Reference section as a climax: weakest
first, strongest last.
- Judge strength by what matters to the reader named in the Reference
  section.
- Connect each point to the one before, scaling up where the facts
  allow.
- Keep the points parallel in form.

## Reference: points and reader
[List the points and say who will read them and what they care about most.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "climax," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.25.34 ("gradatio"); Melanchthon, *Institutiones Rhetoricae* d1r-v; Sherry (1550) 58; Peacham (1577) Q2v-Q3r; Fraunce (1588) 1.17-18; Puttenham (1589) 217 ("the marching figure") (cited by Silva). The narrower example is Romans 5:3-5.
