---
id: simile
title: Simile
kind: term
in_set: "[[figures-of-comparison]]"
names:
  greek: []
  latin: [similitudo]
  english: [likeness]
description: "An explicit comparison, often using like or as."
answers_question: "What is a simile, and when is it better than a metaphor?"
part_of: ["[[figures-of-comparison]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metaphor]]", "[[parabola]]", "[[paradigma]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.11.11
  - Quintilian 8.6.8
  - Melanchthon a8r
silva_url: https://rhetoric.byu.edu/Figures/S/simile.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [simile, comparison, like, as]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Simile

## What simile is
<!-- type: concept -->

Simile comes from the Latin *similis*, "like." It is also called *similitudo* in Latin and likeness in English.

A simile makes a comparison explicit, often with "like" or "as": "My love is like a red, red rose." Silva's examples run from Burns to a rhinoceros that lands "like a garbage bag filled with split pea soup." It differs from [metaphor](metaphor.md) only in stating the comparison.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | si'-mi-lee |
| Greek | None recorded |
| Latin | similitudo |
| English | likeness |
| Topic of invention | Comparison, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Metaphor](metaphor.md), [parabola](parabola.md), [paradigma](paradigma.md) |

> [!note] For Lance
> Simile is a Latin word. Silva gives no Greek headword, so the Latin is kept.

## When it works and when it misfires
<!-- type: principle -->

Stating the comparison makes it easier to follow and easier to qualify. A [metaphor](metaphor.md) asserts. A simile proposes. The figure misfires when the likeness is stretched past where it holds, or when a stock simile is so worn that readers skim past it.

That openness suits explanations for newcomers, such as help articles and onboarding guides. Say where the likeness holds and where the thing differs, so the reader does not carry the comparison too far.

## Example: an explanation built on a familiar habit
<!-- type: example -->

A support article explains why a web app loads faster on the second visit. The engineering version says the browser caches static assets. The article for customers uses a simile: "A cache is like keeping the files you use every day on your desk instead of in the archive downstairs. The first time, you have to go downstairs. After that, they are within reach."

The simile maps a familiar habit onto the technical idea, and it explains the one behavior customers notice: the first visit is slow, later ones are fast. It also explains the fix for a common complaint, since clearing the cache is like clearing the desk. The comparison is explicit, which is what separates simile from [metaphor](metaphor.md) and what makes it a good teaching tool: the reader can see where the likeness holds.

## Machine rhetorics: the most common analogy
<!-- type: machine-rhetorics -->

Asked to explain caching, a model reaches for the most common analogies, often a library or a fridge. They work, but they may not fit the reader. Asking for an analogy drawn from the reader's own field, a chef's prep station for a restaurant software team, gives a simile that fits that reader.

**Claim:** Models produce explanatory similes well, and they default to the most common analogy for a concept.

**Grounds:** Asking for an analogy drawn from the reader's own field gives a simile that fits that reader.

The block below applies simile inside a larger prompt that already states the task.

```markdown
## Principle: simile
Explain the concept with one simile drawn from the reader's field in
the Reference section.
- State the comparison explicitly with "like" or "as."
- Say where the likeness holds and where it stops.

## Reference: concept and reader
[Name the concept and the reader's field or daily work.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "simile," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 3.11.11; Quintilian 8.6.8; Melanchthon a8r (cited by Silva).
