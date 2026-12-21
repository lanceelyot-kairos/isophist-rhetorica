---
id: parecbasis
title: Parecbasis
kind: term
in_set: "[[figures-of-order]]"
names:
  greek: [parecbasis]
  latin: [digressio, egressus, egressio]
  english: [the straggler, figure of digression]
description: "A digression, especially one after the narration that bears on the case though it seems to break the logical order."
answers_question: "What is parecbasis, and how does it differ from digressio?"
part_of: ["[[figures-of-order]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[digressio]]", "[[narratio]]"]
domain: stable
status: draft
sources:
  - Quintilian 4.3, 9.1.28
  - Puttenham (1589) 240
  - Day (1599) 100
silva_url: https://rhetoric.byu.edu/Figures/P/parecbasis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [parecbasis, digression, narratio, arrangement]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Parecbasis

## What parecbasis is
<!-- type: concept -->

Parecbasis, from the Greek for "going aside from the purpose," is a digression. Silva gives it a narrower sense too: a digression that comes after the [narratio](../parts-of-an-oration/narratio.md) and bears on the case, though it looks like a break in the logical order. Puttenham called it "the straggler." Silva points to [digressio](../figures-of-amplification/digressio.md) for examples.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | par-ec'-ba-sis |
| Greek | parecbasis |
| Latin | digressio, egressus, egressio |
| English | the straggler, figure of digression |
| Related | [Digressio](../figures-of-amplification/digressio.md), [narratio](../parts-of-an-oration/narratio.md) |

> [!note] For Lance
> Silva treats parecbasis as the Greek name with a narrower sense than digressio, so both have entries. A merge under the Greek name is possible if you prefer.

## When it works and when it misfires
<!-- type: principle -->

A digression placed after the facts can supply context the facts need, such as background, a precedent or a character sketch, without cluttering the narrative itself.

## Example: a digression placed after the narrative
<!-- type: example -->

An incident report gives the timeline of an outage in order. After the timeline, a short section titled "Why this service is fragile" explains a design decision from three years earlier: the service was built to handle one region and was extended to four without a redesign.

The section interrupts the sequence on purpose. Parecbasis is a digression that comes after the narratio and bears on the case. Readers need the timeline first, to understand what happened, and the background second, to understand why it will happen again. The recommendations that follow depend on the digression: they propose a redesign, not just a fix.

## Machine rhetorics: placed digressions
<!-- type: machine-rhetorics -->

Placed digressions are a structural choice that models make only when asked. A model drafting an incident report will usually put background at the start or leave it out. Naming the background section and its place in the outline produces parecbasis.

**Claim:** Placed digressions are a structural choice that models make only when asked.

**Grounds:** Naming the background section and its place in the outline produces the figure; otherwise background drifts to the start or disappears.

The block below applies parecbasis inside a larger prompt that already states the task.

```markdown
## Principle: parecbasis
After the narrative of events, add one short background section that
explains why the events happened, then continue.
- Title the section plainly.
- Keep it to the background the recommendations depend on.

## Reference: background
[Describe the background and how it bears on the recommendations.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "parecbasis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 4.3 ("parecbasis," "egressus," "egressio"), 9.1.28; Puttenham (1589) 240 ("stragler"); Day (1599) 100 (cited by Silva).
