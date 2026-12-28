---
id: imitation
title: Imitation
kind: term
in_set: "[[rhetorical-pedagogy]]"
names:
  greek: [mimesis]
  latin: [imitatio]
  english: [imitation, imitation of models]
description: "Learning to write by borrowing either the form or the content of a model and supplying the other yourself."
answers_question: "How did imitation work as a method of rhetorical training?"
part_of: ["[[rhetorical-pedagogy]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[rhetorical-analysis]]", "[[rhetorical-exercises]]", "[[copia]]", "[[mimesis]]", "[[invention]]", "[[virtues-of-style]]", "[[amplification]]"]
domain: stable
status: draft
sources:
  - Cicero, De Oratore 2.32-33, 3.31.125
  - Quintilian 10.2
  - Erasmus, Ciceronianus
silva_url: https://rhetoric.byu.edu/Pedagogy/Imitation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [imitation, imitatio, models, apprenticeship, exercitatio]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Imitation

## What imitation is
<!-- type: concept -->

Imitation is the English form of the Latin *imitatio*. Its Greek name is *mimesis*, and it is also called the imitation of models.

It was a basic method in Roman and Renaissance schooling, the practical counterpart (*exercitatio*) to theory (*ars*), the pair discussed under [rhetorical ability](rhetorical-ability.md). It ran at every level. Beginners copied a model's spelling and grammar. More advanced students parsed, then moved into [rhetorical analysis](rhetorical-analysis.md) of figures, arguments and arrangement, recording passages in copybooks to quote or imitate later.

Most imitative exercises took one of two shapes: keep the model's form and supply new content, or keep its content and supply a new form. The aim was a graded apprenticeship in the best expression of the best authors. Imitation was the bridge from reading to writing, and the place where [arrangement](../canons-of-rhetoric/arrangement.md) and [style](../canons-of-rhetoric/style.md) were handled together rather than as separate chapters. It sits close to [amplification](../general-strategies/amplification.md) and variation: students moved from tight imitations to loose ones, using models as starting points for longer work of their own.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | mimesis |
| Latin | imitatio |
| English | imitation, imitation of models |
| Not to be confused with | [Mimesis](../figures-of-description/mimesis.md), which in Silva names a figure (imitating someone's words or manner), not the teaching method |
| Related | [Rhetorical analysis](rhetorical-analysis.md), [rhetorical exercises](rhetorical-exercises.md), [copia](copia.md), [mimesis](../figures-of-description/mimesis.md), [invention](../canons-of-rhetoric/invention.md), [virtues of style](../canons-of-rhetoric/virtues-of-style.md) |

## How to use imitation
<!-- type: task -->

1. Pick a model and decide what to borrow: its form or its content.
2. If borrowing form, keep the structure and supply your own subject.
3. If borrowing content, keep the subject and recast it in a new form.
4. Loosen the imitation over time, until the model is only a starting point.

## When it works and when it misfires
<!-- type: principle -->

A common misreading holds that imitation meant copying style only. Quintilian and Erasmus both teach students to imitate a model's arguments and content as well. The method can go wrong: servile imitation of one author (the Renaissance cult of Cicero) or copying a model's worst habits. Its strength is that it gives students ready ways to express themselves and trains them to see exactly what makes a model work.

In professional writing, imitation is how a writer learns a house style or a new genre. Borrow the structure of a strong proposal or help article and fill it with your own content. Name what you are borrowing, so the shape transfers without the wording.

## Example: borrowing a form, writing new content
<!-- type: example -->

A technical writer admires how a competitor's onboarding guide opens each chapter with the user's goal in one sentence, then lists what the user needs before starting. The writer keeps that form and writes the product's own chapters in it: "Goal: send your first invoice. You'll need: a customer record and a product price."

Imitation was the practical counterpart to theory in Roman and Renaissance schooling. The writer does not copy a word of the competitor's content. What transfers is the shape, and with it the insight about what readers need first. Usability testing shows new users finish setup faster with the new chapter openings.

## Machine rhetorics: imitation is what models do
<!-- type: machine-rhetorics -->

Imitation is the closest classical analogue to how language models produce text, and it is also the best way to direct them. Giving a model one strong example of the form wanted, with a note on what to imitate and what not to, produces closer results than any description of the form.

**Claim:** Imitation is the closest classical analogue to how language models produce text, and it is also the best way to direct them.

**Grounds:** A model given an example of the target form produces it more reliably than one given only a description.

The block below applies imitation inside a larger prompt that already states the task.

```markdown
## Principle: imitation
Write new content in the form of the model passage in the Reference
section. Imitate its structure, not its wording or content.
- Name the features of the form you are imitating.
- Use only the new content given.

## Reference: model and content
[Paste one model passage and the new content to write.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "imitation," rhetoric.byu.edu. CC BY 3.0.
