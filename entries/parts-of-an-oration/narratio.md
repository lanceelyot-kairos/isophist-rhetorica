---
id: narratio
title: Narratio
kind: term
in_set: "[[parts-of-an-oration]]"
names:
  greek: [diegesis]
  latin: [narratio]
  english: [statement of facts]
description: "The statement of facts, the second part of a classical oration."
answers_question: "What is the narratio, and how should background be presented?"
position: 2
part_of: ["[[parts-of-an-oration]]", "[[arrangement]]"]
precedes: ["[[partitio]]"]
follows: ["[[exordium]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[progymnasma-narrative]]", "[[partitio]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 1.8.11-1.9.16
  - Cicero, De Inventione 1.19-21
  - Cicero, Topica 25.97
  - Cicero, De Oratore 2.80.326-2.81.330
  - Quintilian 4.2
silva_url: https://rhetoric.byu.edu/Canons/Arrangement/Narratio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [narratio, statement of facts, background, narrative]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Narratio

## What narratio is
<!-- type: concept -->

Narratio is the Latin name for the statement of facts. Its Greek name is *diegesis*.

It follows the introduction ([exordium](exordium.md)). The speaker gives an account of what happened and explains the nature of the case. Quintilian adds that it is followed by a *propositio*, a summary of the issues or statement of the charge. Students practiced it in the [narrative](../progymnasmata/progymnasma-narrative.md) exercise.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | diegesis |
| Latin | narratio |
| English | statement of facts |
| Related | [Narrative](../progymnasmata/progymnasma-narrative.md), [partitio](partitio.md) |

## When it works and when it misfires
<!-- type: principle -->

The facts section persuades by selection and order even when every fact is true. It works when it gives readers exactly the background they need for the argument that follows. It misfires when it buries the point under history readers do not need, or when its selection is so slanted that readers who know the facts stop trusting the rest.

In a proposal or an incident report, the background section plays this role. Keep it to how things work now, where they break and what that costs, and move the rest to an appendix.

## Example: background in three sentences
<!-- type: example -->

A proposal's background section explains in three sentences how the current process works, where it breaks and what it costs: "Writers submit drafts by email. Reviews get lost in inboxes, and the average draft waits nine days for feedback. That delay pushed three releases last quarter."

The narratio is the account of what happened. This one includes only what the proposal needs: the process, the failure and its cost. Anything else, such as the history of how the email process started, would delay the point and belongs in an appendix if anywhere.

## Machine rhetorics: background bloat
<!-- type: machine-rhetorics -->

Generated reports often overbuild the narratio, with long background sections that delay the point. A model asked for "context" will supply a lot of it. Limiting the background to what the argument needs keeps the reader moving.

**Claim:** Generated reports often overbuild the narratio, with long background sections that delay the point.

**Grounds:** A model asked for context supplies more than the argument needs.

The block below applies narratio inside a larger prompt that already states the task.

```markdown
## Principle: narratio
Write the background in three sentences: how it works now, where it
breaks and what that costs.
- Use only facts from the Reference section.

## Reference: current state
[Describe the current process, its failure and its cost.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "narratio," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 1.8.11-1.9.16; Cicero, *De Inventione* 1.19-21; *Topica* 25.97; *De Oratore* 2.80.326-2.81.330; Quintilian 4.2 (cited by Silva).
