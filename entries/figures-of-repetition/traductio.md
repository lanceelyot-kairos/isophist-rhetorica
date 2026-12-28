---
id: traductio
title: Traductio
kind: term
in_set: "[[figures-of-repetition]]"
names:
  greek: []
  latin: [traductio, traduccio]
  english: [traduccion, the tranlacer]
description: "Repeating the same word in various places throughout a sentence or thought."
answers_question: "What is traductio, and how does it relate to more specific figures of word repetition?"
groups: [idea]
part_of: ["[[figures-of-repetition]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[ploce]]", "[[antanaclasis]]", "[[diaphora]]", "[[polyptoton]]", "[[anaphora]]", "[[epistrophe]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.14.20
  - Sherry (1550) 48
  - Peacham (1577) I3v
  - Puttenham (1589) 213
silva_url: https://rhetoric.byu.edu/Figures/T/traductio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [traductio, word repetition, key terms, consistency]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Traductio

## What traductio is
<!-- type: concept -->

Traductio comes from the Latin for "transference," and is also spelled traduccio. Puttenham called it "the tranlacer."

It repeats one word in various places through a sentence or a passage. It is the general case. Some authorities narrow it to a word repeated with a different meaning (see [ploce](ploce.md), [antanaclasis](antanaclasis.md) and [diaphora](diaphora.md)) or in a different form (see [polyptoton](polyptoton.md)). If the repeated word falls at the start of parallel clauses it becomes [anaphora](anaphora.md), and at their ends it becomes [epistrophe](epistrophe.md).

The *Rhetorica ad Herennium* example repeats "life" three times in one sentence to make a point about what makes a life worth living.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | tra-duk'-ti-o |
| Greek | None recorded |
| Latin | traductio, traduccio |
| English | traduccion, the tranlacer |
| Group | Repetition of ideas |
| Related figures | [Ploce](ploce.md), [antanaclasis](antanaclasis.md), [diaphora](diaphora.md), [polyptoton](polyptoton.md), [anaphora](anaphora.md), [epistrophe](epistrophe.md) |

## When it works and when it misfires
<!-- type: principle -->

Traductio is the figure behind consistent terminology: repeating a key term, instead of varying it, tells readers that you mean the same thing each time. It misfires when the repeated word is not a key term at all, because then the repetition reads as a tic. Repeating a word carelessly is a vice.

Repeating a key term on purpose is good technical writing. In help articles, specifications and policies, pick one word for each thing the reader has to tell apart and use it every time. If a second word slips in, readers will assume it names a second thing.

## Example: one term repeated through a passage
<!-- type: example -->

A help article explains how a product is organized: "A workspace holds projects. Each project belongs to one workspace, and you can move a project to another workspace from its settings. Deleting a workspace deletes every project in it."

Traductio repeats one word in various places through a passage. In technical writing, that repetition is the point: "workspace" and "project" appear every time they are meant, so readers never wonder whether a "space" or a "folder" is something different. Support tickets asking "what's the difference between a workspace and a space?" stop after the article is revised.

## Machine rhetorics: elegant variation
<!-- type: machine-rhetorics -->

Generated prose often avoids traductio when it should use it, varying a key term ("the company," "the firm," "the organization") for style. In technical writing, the variation suggests different things. A term list keeps the key words fixed.

**Claim:** Generated prose often avoids traductio when it should use it, varying a key term for style.

**Grounds:** In technical writing, varying a term suggests that different things are meant.

The block below applies traductio inside a larger prompt that already states the task.

```markdown
## Principle: traductio
Repeat each key term in the Reference section every time it is meant.
Do not vary it.
- Define each term once at first use.

## Reference: terms
[List the key terms.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "traductio," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.14.20 (both the general and the narrower senses); Sherry (1550) 48; Peacham (1577) I3v; Puttenham (1589) 213 (cited by Silva).
