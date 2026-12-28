---
id: conceit
title: Conceit
kind: term
in_set: "[[figures-of-comparison]]"
names:
  greek: []
  latin: []
  english: [conceit, extended metaphor]
description: "An extended metaphor that explores the many qualities of one subject."
answers_question: "What is a conceit, and how does it differ from allegory?"
part_of: ["[[figures-of-comparison]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metaphor]]", "[[simile]]", "[[allegory]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/C/conceit.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [conceit, extended metaphor, Donne, metaphysical poetry]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Conceit

## What conceit is
<!-- type: concept -->

The English word conceit comes from "concept." Silva gives no Greek or Latin name.

A conceit is an extended [metaphor](metaphor.md), popular in the Renaissance and typical of John Donne and John Milton. Silva contrasts it with [allegory](../figures-of-obscuring/allegory.md): an allegory tends to set up one-to-one correspondences, while a conceit takes one subject and explores the metaphorical possibilities in its qualities. Silva points to Robert Herrick's "The Vine" and to the topic of subject and adjuncts (see [topics of invention](../topics-of-invention/topics-of-invention.md)).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | None recorded |
| English | conceit, extended metaphor |
| Related | [Metaphor](metaphor.md), [simile](simile.md), [allegory](../figures-of-obscuring/allegory.md) |

## When it works and when it misfires
<!-- type: principle -->

A conceit rewards attention: each new quality of the vehicle reveals something new about the subject. It wears out when the comparison is pushed past the point where it illuminates. The risk grows with length, because a writer who enjoys the image keeps finding new mappings that teach nothing.

In documentation and training, a conceit works best as a teaching frame with a fixed set of mappings. Each mapping should carry a rule the reader needs. Once those rules are covered, the writer drops the image.

## Example: an extended metaphor that teaches
<!-- type: example -->

An onboarding guide for engineers joining a large codebase treats the code as a city. The old core is the historic district, where nothing gets torn down without a permit, meaning an architecture review.

The services are suburbs, each with its own zoning rules and its own owner. The build system is the transit network: everyone complains about it, and no one can get anywhere without it. The shared libraries are utilities, and you do not dig near them without calling first.

Each extension of the metaphor carries a working rule a new engineer needs. The guide stops there. It does not describe the city's parks or its mayor, because those qualities of the vehicle would teach nothing about the subject.

## Machine rhetorics: metaphor that will not stop
<!-- type: machine-rhetorics -->

Asked to explain a codebase "using a city metaphor," a model extends the comparison through parks, traffic lights, city council and weather, well past the point of usefulness. Extending a comparison is easy to generate. Choosing which qualities of the vehicle map onto real rules is the writer's job.

**Claim:** Asked for a metaphor, models often extend it well past usefulness.

**Grounds:** Extending a comparison is easy to generate. Deciding which qualities of the vehicle actually teach something about the subject is the writer's job.

The block below applies conceit inside a larger prompt that already states the task.

```markdown
## Principle: conceit
Extend the metaphor in the Reference section only through the mappings
listed there.
- Give each mapping one sentence that states the real rule it stands
  for.
- Stop when the listed mappings are done.

## Reference: metaphor and mappings
[Name the subject, the vehicle and each quality of the vehicle paired with the rule it teaches.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "conceit," rhetoric.byu.edu. CC BY 3.0.
- Silva gives a definition and points to Herrick's "The Vine" without listing primary sources.
