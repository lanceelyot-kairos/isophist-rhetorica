---
id: diaeresis
title: Diaeresis
kind: term
in_set: "[[figures-of-division]]"
names:
  greek: [diaeresis]
  latin: [divisio, partitio]
  english: [division]
description: "The logical division of a genus into its species; also, dividing one syllable into two."
answers_question: "What is diaeresis, in its logical and its sound sense?"
part_of: ["[[figures-of-division]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[merismus]]", "[[partitio]]", "[[distributio]]", "[[metaplasm]]"]
domain: stable
status: draft
sources:
  - Isidore 1.35.4
  - Mosellanus a3v
  - Susenbrotus (1540) 23
  - Peacham (1577) E3r
silva_url: https://rhetoric.byu.edu/Figures/D/diaresis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [diaeresis, genus, species, classification]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Diaeresis

## What diaeresis is
<!-- type: concept -->

Diaeresis comes from the Greek for "division." Its Latin names are *divisio* and *partitio*, and in English it is division.

The term has two senses. The first is logical: dividing a genus into its species, as a classification does. The second is a change in sound, a [metaplasm](../metaplasm/metaplasm.md): splitting one syllable into two, as in Silva's example of a professor who pronounced "medieval" as "medi-eval." The figure is related to [partitio](../parts-of-an-oration/partitio.md), the part of an oration that lays out the divisions of a case.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | di-er'-e-sis |
| Greek | diaeresis |
| Latin | divisio, partitio |
| English | division |
| Topic of invention | Division, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Merismus](merismus.md), [partitio](../parts-of-an-oration/partitio.md), [distributio](distributio.md) |

> [!note] For Lance
> Silva's page sits at the URL spelling diaresis. The entry uses the standard spelling.

## When it works and when it misfires
<!-- type: principle -->

Dividing a genus into species is the logic behind taxonomies, content models and navigation. A good diaeresis uses one principle of division at a time. It works when the parts cover the whole and do not overlap. It misfires when principles are mixed, because some items then fit two parts and others fit none.

In workplace writing that means sorting documents by audience, then by task, not by both at once. A content model, a navigation menu or a report's sections can each be tested by naming the one principle behind them.

## Example: dividing by one principle
<!-- type: example -->

A help center has grown to 600 articles with no structure. A content strategist proposes a content model: "Our help content has three types. Concepts explain what something is. Tasks explain how to do something. References list facts a reader looks up." The genus, help content, is divided into species by one principle: what the reader needs at that moment.

The division works because it is complete and the species do not overlap. Writers can classify any article by asking one question, and articles that fit two types are split. A competing proposal had divided content by "beginner, advanced, troubleshooting and API," which mixed principles: audience, topic and genre. That version produced endless arguments about where an article belonged.

## Machine rhetorics: mixed principles
<!-- type: machine-rhetorics -->

A model asked to classify a help center's articles produces fluent categories, often mixing principles: "Getting Started, Advanced Features, Troubleshooting, Billing." Asking the model to state the single principle behind its classification exposes the mixed ones quickly.

**Claim:** Models classify fluently, and their categories often mix principles of division.

**Grounds:** Asking for the principle behind a generated classification exposes the mixed ones quickly.

The block below applies diaeresis inside a larger prompt that already states the task.

```markdown
## Principle: diaeresis
Divide the items in the Reference section into types using one
principle of division.
- State the principle first.
- Make every type follow from that principle.
- Flag any item that fits more than one type.

## Reference: items
[List the items to classify and the reader's need they serve.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "diaeresis," rhetoric.byu.edu. CC BY 3.0.
- Isidore 1.35.4; Mosellanus a3v (sense 2); Susenbrotus (1540) 23; Peacham (1577) E3r (cited by Silva).
