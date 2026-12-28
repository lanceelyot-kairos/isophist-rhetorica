---
id: progymnasma-proverb
title: Proverb
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [gnome]
  latin: [sententia]
  english: [proverb, maxim, sentence]
description: The fourth progymnasma, in which a student expands a general saying with no named author, using the same headings as the chreia.
answers_question: How did students expand a proverb or maxim, and how does it differ from a chreia?
position: 4
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-refutation]]"]
follows: ["[[progymnasma-chreia]]"]
opposes: []
prepares_for: ["[[progymnasma-commonplace]]"]
employs: ["[[maxim]]", "[[sententia]]"]
related: ["[[progymnasma-chreia]]", "[[amplification]]", "[[gnome]]"]
domain: stable
status: draft
sources:
  - Aphthonius, Progymnasmata, on maxim
  - Hermogenes (attributed), Progymnasmata, on maxim
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Proverb.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [proverb, maxim, sententia, amplification]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Proverb

## What the proverb exercise is
<!-- type: concept -->

The proverb exercise is [*gnome*](../figures-of-amplification/gnome.md) in Greek and *sententia* in Priscian's Latin. In English it is a proverb or maxim, and older English called it a "sentence."

It takes a general statement that recommends or warns against something and expands it into a short essay. It follows the [chreia](progymnasma-chreia.md) closely and uses nearly the same headings. The difference is the source: a chreia belongs to a named person, while a proverb or maxim circulates without an author, as common wisdom.

That difference changes the first heading. With no speaker to praise, the writer praises the saying, and the essay has to earn its authority from reasons and examples, not from a famous name.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | gnome |
| Latin | sententia (Priscian) |
| English | proverb, maxim; "sentence" in older English |
| Set and position | [Progymnasmata](progymnasmata.md), 4 of 14 |
| Previous and next | [Chreia](progymnasma-chreia.md), [refutation](progymnasma-refutation.md) |
| Differs from chreia | No named author; the saying is general |

## How to expand a proverb
<!-- type: task -->

1. Praise the saying.
2. Paraphrase it in your own words.
3. Explain why it holds.
4. Introduce a contrast: what happens to those who ignore it.
5. Introduce a comparison.
6. Give an example.
7. Support it with testimony from others.
8. Close with a brief conclusion.

## When it works and when it misfires
<!-- type: principle -->

Choose a maxim a reasonable reader could doubt, or one whose application is not obvious. Amplifying a truism that nobody disputes produces an essay with nothing at stake.

The exercise also corrects a common habit. Writers often end a piece with a maxim that the piece never argued for. Here the maxim comes first and the writing has to justify it, which is the right order.

## Example: a maxim for documentation writers
<!-- type: example -->

Maxim: write for the reader who skims.

A sketch through the headings: the advice is old in journalism and still underused in documentation (praise). Most readers scan for the part they need (paraphrase), because they arrive with a task, not an afternoon (cause). A page written for the reader who reads every word fails the many who do not (contrast).

A good page works like a hardware store aisle, with labels you can read from the end (comparison). A setup guide rebuilt with task headings and one-line summaries cuts support tickets (example). Nielsen Norman Group's eye-tracking studies of web reading point the same way (testimony). Write the headings first, then the paragraphs (epilogue).

## Machine rhetorics: the unearned maxim
<!-- type: machine-rhetorics -->

Generated paragraphs often close on a maxim the paragraph did not earn: "After all, clarity is kindness." The proverb exercise reverses the order. It starts from the maxim and earns it through the headings, so the maxim arrives as a conclusion the reader has been led to.

**Claim:** The aphoristic closing line is one of the most recognizable marks of machine-generated prose.

**Grounds:** Checklists for spotting AI-sounding writing, including the slop check used in this collection's workflow, flag the one-line closer: a short, quotable maxim appended to a paragraph that did not argue for it.

The block below applies proverb inside a larger prompt that already states the task.

```markdown
## Principle: proverb
Expand the maxim in the Reference section into a short essay using the
proverb exercise's headings: praise, paraphrase, cause, contrast,
comparison, example, testimony, conclusion.
- Drop any heading that does not fit.
- Use only real examples and verified testimony.
- Do not close with a new maxim.

## Reference: maxim and example
[State the maxim and one real example of it.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: proverb," rhetoric.byu.edu. CC BY 3.0. Silva's page includes its own amplification of a biblical proverb (Proverbs 21:9) worked through the headings; it is not reproduced here.
- Aphthonius and Hermogenes, *Progymnasmata*, on maxim. Translation in Kennedy, *Progymnasmata* (2003).
