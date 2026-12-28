---
id: restrictio
title: Restrictio
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: []
  latin: [restrictio]
  english: [restriction, the exception]
description: "Making an exception to a statement already made, limiting what was said."
answers_question: "What is restrictio?"
part_of: ["[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[epanorthosis]]", "[[anesis]]", "[[subtraction]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) K2r
silva_url: https://rhetoric.byu.edu/Figures/R/restrictio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [restrictio, exception, qualification, limitation]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Restrictio

## What restrictio is
<!-- type: concept -->

Restrictio comes from the Latin *restringere*, "to restrain." In English it is restriction or the exception.

It makes an exception to a statement already made, limiting what was said. Silva's example: "'She's the most beautiful woman in the world, present company excepted,' he said to his wife." Silva relates it to correctio ([epanorthosis](../figures-of-pathos/epanorthosis.md)) and files it under the general strategy of [subtraction](../general-strategies/subtraction.md). Silva gives no Greek name.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | re-strik'-ti-o |
| Greek | None recorded |
| Latin | restrictio |
| English | restriction, the exception |
| Related | [Epanorthosis](../figures-of-pathos/epanorthosis.md), [anesis](anesis.md) |

## When it works and when it misfires
<!-- type: principle -->

An exception added after the fact can rescue a claim that was too broad, or, as in Silva's example, rescue the speaker. Placed after a sweeping statement, it shows the speaker knows the limits of their claim. It misfires when the exception swallows the claim, or when so many exceptions pile up that the reader cannot tell what still holds.

In announcements, policies and release notes, state the broad rule with confidence and then name the one exception and its date. A specific exception reads as care, where a general hedge reads as doubt.

## Example: an exception that keeps the claim true
<!-- type: example -->

A web team announces a site migration: "Every page moves to the new site on Monday, except the archived release notes, which stay where they are until June." The broad claim is simple and memorable. The exception keeps it true.

Without the restrictio, customers who bookmarked old release notes would find broken links and conclude the migration failed. With a hedge in place of the exception ("most pages will likely move"), readers would not know what to expect. Restrictio states the claim with full confidence and then names exactly where it does not hold, which is clearer than either overclaiming or blanket hedging.

## Machine rhetorics: omitting or hedging
<!-- type: machine-rhetorics -->

Generated announcements tend to fail in one of two directions. Either the exception is omitted ("All pages move Monday") or every claim is hedged ("Most content should be migrated"). Restrictio states the claim and then the specific exception, which a model will do when the exception is given.

**Claim:** Generated text either omits exceptions or hedges every claim in advance.

**Grounds:** Restrictio states the claim and then names the specific exception, which is clearer than blanket hedging.

The block below applies restrictio inside a larger prompt that already states the task.

```markdown
## Principle: restrictio
State the main claim plainly, then name each exception in the
Reference section.
- Do not hedge the main claim.
- Give each exception its scope and, if known, its date.

## Reference: claim and exceptions
[State the general claim and list the exceptions.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "restrictio," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) K2r (cited by Silva).
