---
id: aphaeresis
title: Aphaeresis
kind: term
in_set: "[[metaplasm]]"
names:
  greek: [aphaeresis, apheresis]
  latin: [ablatio]
  english: [abstraction from the first]
description: "Omitting a letter or syllable from the beginning of a word."
answers_question: "What is aphaeresis?"
part_of: ["[[metaplasm]]"]
precedes: []
follows: []
opposes: ["[[prothesis]]"]
prepares_for: []
employs: []
related: ["[[prothesis]]", "[[apocope]]", "[[syncope]]"]
domain: stable
status: draft
sources:
  - Isidore 1.35.3
  - Mosellanus a3r-v
  - Susenbrotus (1540) 20
  - Sherry (1550) 26
  - Wilson (1560) 202
  - Peacham (1577) E2r
silva_url: https://rhetoric.byu.edu/Figures/A/aphaeresis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [aphaeresis, clipping, dropped syllable, metaplasm]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Aphaeresis

## What aphaeresis is
<!-- type: concept -->

Aphaeresis comes from the Greek for "a taking away." It is also spelled apheresis, its Latin name is *ablatio*, and in English it is "abstraction from the first."

It omits a letter or syllable at the beginning of a word. Silva's examples: "'rithmetic" for "arithmetic," and "The King hath cause to plain" for "complain" (*King Lear* 3.1.39). Its opposite is [prothesis](prothesis.md).

Silva also lists it among the [figures of omission](../figures-of-omission/figures-of-omission.md). Many everyday English words began as aphaeresis: "bus" from "omnibus," "phone" from "telephone."

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | aph-aer'-e-sis |
| Greek | aphaeresis, apheresis |
| Latin | ablatio |
| English | abstraction from the first |
| Related | [Prothesis](prothesis.md), [apocope](apocope.md), [syncope](syncope.md) |

## When it works and when it misfires
<!-- type: principle -->

Clipping the front of a word makes it informal and fast. Once a clipped form becomes standard, it is no longer a figure, just a word. Before that point, a clipped form reads as casual, and in the wrong document it reads as careless.

In workplace writing the choice tracks register. Chat and quick notes can take clipped forms. Reports, customer emails and anything an auditor may read take the full word.

## Example: a dropped syllable in a team channel
<!-- type: example -->

In a team chat, an engineer writes: "'Cause the build failed, I'm rerunning." The dropped first syllable is aphaeresis, and it is fine in a channel where speed matters and everyone knows the speaker.

In the incident report written later that day, the same engineer writes "because." The shortened form signals informality, which suits chat and does not suit a document that may be read by a director or an auditor. The engineer switches registers without thinking about it, which is what fluent writers do.

## Machine rhetorics: informal forms and register
<!-- type: machine-rhetorics -->

Informal clipped forms in generated text depend on the register requested. A model asked for a casual tone may clip words in a way that reads as careless in a formal context. Naming the document type keeps the register right.

**Claim:** Informal clipped forms in generated text depend on the register requested.

**Grounds:** A model asked for casual tone may carry clipped forms into contexts that need full ones.

The block below applies aphaeresis inside a larger prompt that already states the task.

```markdown
## Principle: aphaeresis
Use full word forms in formal documents. Allow clipped forms only in
the informal channels listed in the Reference section.

## Reference: document type
[Say whether the text is chat, email or a formal document.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "aphaeresis," rhetoric.byu.edu. CC BY 3.0.
- Isidore 1.35.3; Mosellanus a3r-v ("aphaeresis," "ablatio"); Susenbrotus (1540) 20; Sherry (1550) 26 ("apheresis," "ablatio"); Wilson (1560) 202 ("abstraction from the first"); Peacham (1577) E2r (cited by Silva).
