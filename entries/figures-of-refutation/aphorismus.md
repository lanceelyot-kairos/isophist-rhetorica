---
id: aphorismus
title: Aphorismus
kind: term
in_set: "[[figures-of-refutation]]"
names:
  greek: [aphorismus]
  latin: []
  english: [questioning a word]
description: "Calling into question the proper use of a word."
answers_question: "What is aphorismus?"
part_of: ["[[figures-of-refutation]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[paradiastole]]", "[[horismus]]", "[[topic-notation]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/A/aphorismus.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [aphorismus, word use, definition, naming]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Aphorismus

## What aphorismus is
<!-- type: concept -->

Aphorismus comes from the Greek for "a distinction, definition." In English it can be called questioning a word.

It calls into question the proper use of a word. Silva's example is Richard II, who asks how anyone can call him a king when "I live with bread like you, feel want, taste grief, need friends." Silva relates it to the [topic of notation and conjugates](../topics-of-invention/topic-notation.md), which argues from names and their forms (see [topics of invention](../topics-of-invention/topics-of-invention.md)). Aphorismus refutes by attacking the label rather than the claim.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a-phor-is'-mus |
| Greek | aphorismus |
| Latin | None recorded |
| English | questioning a word |
| Related | [Paradiastole](../figures-of-substitution/paradiastole.md), [horismus](../figures-of-definition/horismus.md) |

## When it works and when it misfires
<!-- type: principle -->

Words carry claims inside them. Questioning whether a word fits can undo an argument that depended on the word's connotations without engaging its other premises. It misfires when the challenge is a quibble over a word that carries no weight in the argument, which reads as evasion.

In planning meetings and status reports, watch for labels such as "quick," "minor" or "simple" that let a change skip a step. Ask what the word claims and whether the facts support it.

## Example: questioning the word itself
<!-- type: example -->

In a planning meeting, a product owner keeps calling a proposed change a "quick fix." An engineer objects: "You keep calling it a quick fix. A change that touches billing, authentication and the mobile app isn't quick by any measure we use."

Aphorismus calls into question the proper use of a word. The objection is to the label, not the change, and the label matters, because "quick fix" had been used to skip the design review. Once the word is challenged, the change goes through review, which finds a problem with refunds. The meeting notes now say "cross-system change."

## Machine rhetorics: questioning vocabulary
<!-- type: machine-rhetorics -->

Generated text rarely questions its own vocabulary. Aphorismus is a useful editing move: ask a model whether each label in a draft fits what it names. "Simple," "minor" and "quick" are the words most worth checking.

**Claim:** Generated text rarely questions its own vocabulary.

**Grounds:** Aphorismus is a useful editing move for checking whether labels like "simple" or "minor" fit what they name.

The block below applies aphorismus inside a larger prompt that already states the task.

```markdown
## Principle: aphorismus
Check each label in the draft against the facts in the Reference
section.
- Quote any label that does not fit.
- Suggest a more accurate word.

## Reference: facts
[Describe what the labels refer to.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "aphorismus," rhetoric.byu.edu. CC BY 3.0.
- Silva gives a definition and an example from *Richard II* 3.2.174-177.
