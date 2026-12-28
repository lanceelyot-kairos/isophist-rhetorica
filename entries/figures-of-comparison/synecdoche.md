---
id: synecdoche
title: Synecdoche
kind: term
in_set: "[[figures-of-comparison]]"
names:
  greek: [synecdoche]
  latin: [intellectio, pars pro toto]
  english: [figure of quick conceit]
description: "Naming a part for the whole, or the whole for a part; also genus for species and the reverse."
answers_question: "What is synecdoche, and how does it differ from metonymy?"
part_of: ["[[figures-of-comparison]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metonymy]]", "[[merismus]]", "[[diaeresis]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.33.44-45
  - Quintilian 8.6.19-22
  - Trebizond 61r
  - Susenbrotus (1540) 7-8
  - Sherry (1550) 42
  - Peacham (1577) C3r
  - Fraunce (1588) 1.8-11
  - Puttenham (1589) 196, 205
  - Day (1599) 78
  - Hoskins (1599) 11
  - Melanchthon (1531) b1r
silva_url: https://rhetoric.byu.edu/Figures/S/synecdoche.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [synecdoche, part for whole, metonymy, trope]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Synecdoche

## What synecdoche is
<!-- type: concept -->

Synecdoche comes from the Greek for "taking together." Its Latin names are *intellectio* and *pars pro toto*, and Puttenham called it the "figure of quick conceit."

It names a part for the whole ("five hundred head" of cattle, "a new set of wheels") or the whole for a part, and also genus for species or the reverse ("the point of my steel" for a sword). Its nearest relative is [metonymy](metonymy.md). The usual line is that synecdoche stays inside the thing (its parts or kinds) while metonymy reaches to things associated with it.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | si-nek'-do-kee |
| Greek | synecdoche |
| Latin | intellectio, pars pro toto |
| English | figure of quick conceit |
| Topic of invention | Whole and parts; genus and species, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Metonymy](metonymy.md), [merismus](../figures-of-division/merismus.md), [diaeresis](../figures-of-division/diaeresis.md) |

## When it works and when it misfires
<!-- type: principle -->

Synecdoche chooses which part stands for the whole, and that choice directs attention. "Hands" for workers stresses labor. "Heads" for people stresses counting. The figure misfires when the part chosen says something about people that the writer did not mean.

In workplace writing, "headcount" and "seats" are synecdoches that shape how people are discussed. Naming people by the work they do keeps the purpose of a request in view.

## Example: the part that says what people are for
<!-- type: example -->

A release manager writes a staffing request: "We need two more pairs of eyes on the release." The part, eyes, stands for the whole person, and it says exactly what the new people are for: reviewing. The request is approved for two reviewers, not two developers, which is what the manager wanted.

Synecdoche chooses which part stands for the whole, and that choice carries meaning. The same company's planning documents talk about "headcount" and "seats." Those synecdoches name people by the space or count they occupy. A team lead revising the hiring plan changes "fill four seats" to "hire four writers who can test what they document," which states the work instead of the slot.

## Machine rhetorics: parts that stand for people
<!-- type: machine-rhetorics -->

Generated business prose reproduces workplace synecdoches such as "headcount," "talent" and "resources" without noticing what they stress. When people are the subject, it is worth asking a model to name them by the work they will do.

**Claim:** Generated business prose reproduces workplace synecdoches without noticing what they stress.

**Grounds:** When people are the subject, it is worth checking which part of them the language has chosen to name.

The block below applies synecdoche inside a larger prompt that already states the task.

```markdown
## Principle: synecdoche
When referring to people, name them by the work they do, unless the
Reference section approves a synecdoche.
- Avoid "headcount," "resources" and "seats" for people.
- If a part stands for the whole, choose a part that says what the
  person is for.

## Reference: roles
[Describe the people and the work they will do.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "synecdoche," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.33.44-45 ("intellectio"); Quintilian 8.6.19-22; Trebizond 61r; Susenbrotus (1540) 7-8; Sherry (1550) 42; Peacham (1577) C3r; Fraunce (1588) 1.8-11; Puttenham (1589) 196, 205 ("figure of quick conceite"); Day (1599) 78; Hoskins (1599) 11; Melanchthon (1531) b1r (cited by Silva).
