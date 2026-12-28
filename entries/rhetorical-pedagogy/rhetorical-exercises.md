---
id: rhetorical-exercises
title: Rhetorical exercises
kind: term
in_set: "[[rhetorical-pedagogy]]"
names:
  greek: []
  latin: [exercitatio]
  english: [rhetorical exercises, variation exercises]
description: "The graded practice of rhetorical schooling, from varying a sentence to translating, paraphrasing and condensing whole passages."
answers_question: "What exercises did rhetorical schooling use to build skill?"
part_of: ["[[rhetorical-pedagogy]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[progymnasmata]]", "[[declamation]]", "[[imitation]]", "[[copia]]", "[[general-strategies]]", "[[amplification]]", "[[abbreviation]]"]
domain: stable
status: draft
sources:
  - Burton 1994, ch. 5-6
  - Erasmus, De copia
  - Vives, De ratione studii puerilis
silva_url: https://rhetoric.byu.edu/Rhetorical_Exercises.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [exercises, variation, double translation, metaphrasis, paraphrasis, epitome]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Rhetorical exercises

## What rhetorical exercises is
<!-- type: concept -->

Rhetorical exercises go by the Latin *exercitatio*, and the kinds that rework a model are also called variation exercises.

Rhetoric has always been practical, and since the Sophists it has supplied exercises to prepare students to speak and write. Practice speeches dominate: the [progymnasmata](../progymnasmata/progymnasmata.md), fourteen preliminary exercises in the skills a full speech needs, and [declamation](declamation.md), complete practice orations. Both rest on [imitation](imitation.md) and close [rhetorical analysis](rhetorical-analysis.md) of models, from which students gathered commonplaces, descriptions, maxims and figures to reuse.

Alongside the speeches ran exercises in imitation, [amplification](../general-strategies/amplification.md) and variation, used both before practice speeches and to polish them. These draw on the four categories of change in [general rhetorical strategies](../general-strategies/general-strategies.md): change the content of a model while keeping its form, or change its form while keeping its content.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | exercitatio |
| English | rhetorical exercises, variation exercises |
| Varying a sentence | Adding, subtracting, inverting and substituting elements; Erasmus gives about 150 versions of one sentence |
| Double translation | Vives: translate a passage out of Latin, wait a day, translate it back without the original |
| Metaphrasis | Translating within one language from one genre to another, such as a prose letter into a poem |
| Paraphrasis | Restating a passage in other words, not shortening it |
| Epitome | Condensing a passage to a pithy summary; see [abbreviation](../general-strategies/abbreviation.md) |
| Related | [Progymnasmata](../progymnasmata/progymnasmata.md), [declamation](declamation.md), [imitation](imitation.md), [copia](copia.md), [general rhetorical strategies](../general-strategies/general-strategies.md), [amplification](../general-strategies/amplification.md), [abbreviation](../general-strategies/abbreviation.md) |

## How to use rhetorical exercises
<!-- type: task -->

1. Start with a single model sentence and write ten versions using addition, subtraction, transposition and substitution.
2. Paraphrase a paragraph without shortening it.
3. Condense the same paragraph to one sentence (epitome).
4. Recast it in another genre (metaphrasis).
5. Translate it into another language and back after a day's rest, then compare with the original.

## When it works and when it misfires
<!-- type: principle -->

Each exercise isolates one kind of control. Paraphrase trains saying the same thing differently. Epitome trains finding what matters, and metaphrasis trains genre awareness.

Double translation is the oldest form of the round trip that tests whether meaning survives a change of form. The exercises misfire when they are done as drills with no reader in mind, so the versions differ in wording but not in what they do.

In professional writing the same exercises turn up whenever one source has to serve several audiences. Condensing a report into an email or a banner shows which point matters most, and that point often belongs at the top of the original too.

## Example: one memo, three metaphrases
<!-- type: example -->

A policy team turns a dense two-page memo about a new expense rule into three forms. First an FAQ, with the eight questions employees are most likely to ask. Then a three-sentence email for managers. Then a two-sentence banner for the expense tool: "Receipts are now required for purchases over $25. Submit them with your claim."

Each version is a metaphrasis, a change of form. Writing the banner, an epitome, exposed which point mattered most: the threshold. The team moved that sentence to the top of the original memo too. The classical exercises survive in professional writing because they make writers see what the content really is.

## Machine rhetorics: exercises as prompts
<!-- type: machine-rhetorics -->

The classical exercises translate directly into prompt patterns: paraphrase, epitome, metaphrasis and sentence variation are among the most common requests made of language models. Naming the exercise and its rule in the prompt gives a clearer target than "rewrite this."

**Claim:** The classical exercises translate directly into prompt patterns: paraphrase, epitome, metaphrasis and sentence variation are all one-line requests.

**Grounds:** The exercises remain useful for the writer, not only the model. Asking for twenty variations of a sentence and choosing among them is Erasmus's exercise with the drafting outsourced and the judging kept.

The block below applies rhetorical exercises inside a larger prompt that already states the task.

```markdown
## Principle: rhetorical exercises
Rewrite the source in the Reference section in each form listed: an
FAQ, a three-sentence email and a two-sentence banner.
- Keep every fact consistent across forms.
- Lead each form with the point that matters most.

## Reference: source and forms
[Paste the source and the forms needed.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "rhetorical exercises," rhetoric.byu.edu. CC BY 3.0.
