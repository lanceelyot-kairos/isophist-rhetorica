---
id: horismus
title: Horismus
kind: term
in_set: "[[figures-of-definition]]"
names:
  greek: [horismus, orismus]
  latin: [definitio, finitio]
  english: [definer of difference, definition]
description: "A clear, brief definition, especially one that explains the difference between related terms."
answers_question: "What is horismus, and why define by difference?"
part_of: ["[[figures-of-definition]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[stasis]]", "[[periphrasis]]", "[[systrophe]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.25.35 (definitio)
  - Sherry (1550) 58
  - Puttenham (1589) 239
  - Day (1599) 97
silva_url: https://rhetoric.byu.edu/Figures/H/horismus.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [horismus, definition, difference, terms]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Horismus

## What horismus is
<!-- type: concept -->

Horismus comes from the Greek for "boundary." It is also spelled orismus, and its Latin names are *definitio* and *finitio*. Puttenham called it the "definer of difference."

It gives a clear, brief definition, especially by explaining how a term differs from related ones. Silva's examples range from a philosophical definition of truth to a long, hostile definition of beauty.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | hor-is'-mus |
| Greek | horismus, orismus |
| Latin | definitio, finitio |
| English | definer of difference, definition |
| Related | [Stasis](../canons-of-rhetoric/stasis.md), [periphrasis](periphrasis.md), [systrophe](systrophe.md) |

## When it works and when it misfires
<!-- type: principle -->

Defining by difference is efficient: it tells the reader what category the term belongs to and what sets it apart. A definition that leaves out the difference ("a bug is a kind of problem") defines nothing. Horismus also misfires when the boundary is drawn against a term nobody would confuse with this one, or when the difference it names is one readers cannot check.

In professional writing it belongs wherever two terms sit close together, such as severity levels or user roles. Define each against its nearest neighbor and give the test a reader can apply to choose between them.

## Example: definitions by difference
<!-- type: example -->

A technical writing team's style guide has three admonition types, and writers use them interchangeably. The new entry defines each by how it differs from the other two: "A warning tells the reader about a risk to their data or safety. A caution tells them about a risk to equipment or work in progress. A note gives useful information with no risk attached."

Each definition draws a boundary against its neighbors, which is what horismus does. A writer unsure whether to use a warning can now ask a single question: is there a risk to data or safety? The guide adds one test case for each, such as "Deleting a project removes all its files permanently" (warning). Misuse in reviewed drafts falls by half within a month.

## Machine rhetorics: definitions without difference
<!-- type: machine-rhetorics -->

Asked to define "caution," a model places it in its category ("a type of admonition that alerts users to potential issues") and stops. That definition does not separate caution from warning. Asking for the difference from the nearest related term turns a generic definition into horismus.

**Claim:** Generated definitions often place a term in its category and stop.

**Grounds:** Asking for the difference from the nearest related term is a simple prompt that turns a generic definition into horismus.

The block below applies horismus inside a larger prompt that already states the task.

```markdown
## Principle: horismus
Define each term in the Reference section by how it differs from the
nearest related terms.
- Give each definition in one sentence.
- State the test a reader can apply to tell them apart.
- Give one example for each term.

## Reference: terms
[List the related terms to define and any existing usage rules.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "horismus," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.25.35 ("definitio"); Sherry (1550) 58; Puttenham (1589) 239 ("definer of difference"); Day (1599) 97 (cited by Silva).
