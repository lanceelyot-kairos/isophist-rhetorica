---
id: apophasis
title: Apophasis
kind: term
in_set: "[[figures-of-refutation]]"
names:
  greek: [apophasis]
  latin: [expeditio]
  english: [expedition, quick dispatch, the speedie dispatcher]
description: "Listing the possible reasons or explanations, rejecting all but one, and affirming that one."
answers_question: "What is apophasis, and how does the method of elimination work?"
part_of: ["[[figures-of-refutation]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[anthypophora]]", "[[procatalepsis]]", "[[enumeratio]]"]
domain: stable
status: draft
sources:
  - Sherry (1550) 54
  - Smith, Mystery of Rhetoric 250-51
  - Rhetorica ad Herennium 4.29.40-41
  - Peacham (1577) T4r
  - Puttenham (1589) 241
  - Day (1599) 98
silva_url: https://rhetoric.byu.edu/Figures/A/apophasis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [apophasis, expeditio, elimination, method of residues]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Apophasis

## What apophasis is
<!-- type: concept -->

Apophasis comes from the Greek for "denial." Its Latin name is *expeditio*, and in English it is called expedition, quick dispatch or "the speedie dispatcher."

It lists several reasons why something should or should not be done, rejects them and affirms the one that remains. Silva describes *expeditio* as more a method of argument than a figure, sometimes called the "method of residues."

The term apophasis is also widely used today for mentioning something by saying you will not mention it. Silva files that sense under other names. This entry follows Silva's sense.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a-pof'-a-sis |
| Greek | apophasis |
| Latin | expeditio |
| English | expedition, quick dispatch, the speedie dispatcher |
| Related | [Anthypophora](anthypophora.md), [procatalepsis](procatalepsis.md), [enumeratio](../figures-of-amplification/enumeratio.md) |

> [!note] For Lance
> Expeditio is merged here as the Latin name, following Silva's own cross-reference. The modern sense of apophasis (raising a point by claiming not to) is not covered. It belongs with paralipsis in a later batch.

## How to argue by elimination
<!-- type: task -->

1. List every plausible explanation or option.
2. Rule each out with a reason, except one.
3. Affirm the one that remains.

## When it works and when it misfires
<!-- type: principle -->

Elimination persuades only if the list is complete. A missed option undoes the conclusion, so the list must be one the audience accepts as exhaustive. Each option also needs its own evidence, or the reader sees assertions where there should be tests.

In a root cause analysis or an options memo, list every plausible cause, rule each out with the record that clears it, and invite reviewers to name any you missed. An added line about a forgotten option costs less than a wrong conclusion.

## Example: eliminating causes to find the one that remains
<!-- type: example -->

An engineer writes the root cause section of an outage report: "The failure wasn't the database, which stayed healthy throughout. Its metrics show no errors. It wasn't the network, which shows no dropped packets. That leaves the deploy at 14:02, which matches the first error to the second and touched the connection pool."

Apophasis lists possible reasons, rejects them and affirms the one that remains. The structure makes the diagnosis convincing because the reader sees the alternatives ruled out with evidence. A reviewer asks whether the load balancer was considered, and the engineer adds a line: its logs were clean too.

## Machine rhetorics: incomplete lists
<!-- type: machine-rhetorics -->

Generated diagnostic reasoning can sound like sound elimination while skipping options. A model lists the usual suspects and rules them out, but the list may not include the real cause. The elimination is only as good as the list.

**Claim:** Generated diagnostic reasoning can sound like sound elimination while skipping options.

**Grounds:** A model lists the usual suspects, and the real cause may not be among them.

The block below applies apophasis inside a larger prompt that already states the task.

```markdown
## Principle: apophasis
List every possible cause in the Reference section, rule each out with
evidence, and name the one that remains.
- Give the evidence for each elimination.
- Ask what other causes should be on the list.

## Reference: causes and evidence
[List the possible causes and the evidence for each.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "apophasis," rhetoric.byu.edu. CC BY 3.0.
- Sherry (1550) 54; Smith 250-51; *Rhetorica ad Herennium* 4.29.40-41; Peacham (1577) T4r; Puttenham (1589) 241; Day (1599) 98 (cited by Silva on the apophasis and expeditio pages).
