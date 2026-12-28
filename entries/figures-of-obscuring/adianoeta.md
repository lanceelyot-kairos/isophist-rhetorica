---
id: adianoeta
title: Adianoeta
kind: term
in_set: "[[figures-of-obscuring]]"
names:
  greek: [adianoeta]
  latin: []
  english: [double meaning]
description: "An expression with an obvious meaning and a second, subtle one, often at odds with the first."
answers_question: "What is adianoeta, and how does it differ from irony?"
part_of: ["[[figures-of-obscuring]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[irony]]", "[[allegory]]", "[[schematismus]]", "[[noema]]"]
domain: stable
status: draft
sources:
  - Quintilian 8.2.20
silva_url: https://rhetoric.byu.edu/Figures/A/adianoeta.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [adianoeta, double meaning, double entendre, irony]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Adianoeta

## What adianoeta is
<!-- type: concept -->

Adianoeta is also called double meaning.

It carries an obvious meaning and a second, subtle one, often at odds with the first. Silva's example comes from Quintilian: "The man laid upon himself," which only hints that a man tore at his own limbs. Silva calls it a kind of [irony](../figures-of-semantic-inversion/irony.md), with a difference: irony usually wants one meaning understood, while adianoeta counts on both, playing on how different audiences will hear the same words. In that it resembles [allegory](allegory.md), which also keeps a literal and a symbolic sense.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a-di-a-no-ee'-ta |
| Greek | adianoeta |
| Latin | None recorded |
| English | double meaning |
| Related | [Irony](../figures-of-semantic-inversion/irony.md), [allegory](allegory.md), [schematismus](schematismus.md), [noema](noema.md) |

## When it works and when it misfires
<!-- type: principle -->

A double meaning lets a speaker address two audiences at once. It works when each audience gets the meaning meant for it, and backfires when the wrong group catches the second sense. It also depends on shared history, so a line that is affectionate in the room can read as a dig on the page.

In workplace writing adianoeta belongs in speech among people who know each other, such as a toast or a team meeting. A written record such as a review, a reference or a report should carry one meaning, because its later readers lack the context to choose.

## Example: a toast with two meanings
<!-- type: example -->

At a retirement party for a long-serving engineering director, a colleague raises a glass: "No one has ever doubted that Pat says exactly what Pat thinks." The room laughs, and the laugh has two parts.

Colleagues who admired Pat's candor hear praise: a leader who never hid bad news. Colleagues who were on the other end of a blunt design review hear something drier: Pat was not always easy to work for. Adianoeta carries an obvious meaning and a subtle second one at odds with it.

The toast works because both meanings are true and affectionate, and because Pat, who is laughing hardest, knows it. In a written performance review, the same sentence would be a problem, because a reader without the shared history could not tell which meaning was intended.

## Machine rhetorics: meanings that depend on the group
<!-- type: machine-rhetorics -->

Ask a model whether the toast is a compliment and it will usually say yes. The second meaning depends on what a particular group knows about Pat, which the model does not. A model can be asked to flag sentences that might carry a second meaning for some readers, which is a useful check on any document that will be read outside its original group.

**Claim:** Detecting adianoeta in text is harder for models than detecting plain irony.

**Grounds:** The second meaning depends on what a particular group knows, which a model reading the text alone cannot see.

The block below applies adianoeta inside a larger prompt that already states the task.

```markdown
## Principle: adianoeta
Check the draft for sentences that a reader in the Reference section
could read in two ways.
- Quote each sentence and give both readings.
- Mark whether the second reading could embarrass or mislead.

## Reference: readers
[Describe who will read this and what they know about the people mentioned.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "adianoeta," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 8.2.20 (cited by Silva).
