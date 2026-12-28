---
id: content-and-form
title: Content and form
kind: term
in_set: "[[encompassing-terms]]"
names:
  greek: [logos/lexis]
  latin: [res/verba]
  english: [content and form, matter and words]
description: "The working division between what is communicated and how it is communicated."
answers_question: "Why does rhetoric divide content from form, and where does the division break down?"
part_of: ["[[encompassing-terms]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[rhetoric]]", "[[imitation]]", "[[style]]", "[[invention]]", "[[copia]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Encompassing%20Terms/Content%20and%20Form.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [content, form, res, verba, copia, imitation]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Content and form

## What content and form is
<!-- type: concept -->

Content and form is also called matter and words. Aristotle's Greek pair is *logos* (the reasoned content) and *lexis* ([style](../canons-of-rhetoric/style.md) and [delivery](../canons-of-rhetoric/delivery.md)). Roman writers such as Quintilian spoke of *res* (things) and *verba* (words), and Erasmus kept the pair in the title of his textbook on abundance, *De copia verborum ac rerum* (see [copia](../rhetorical-pedagogy/copia.md)).

Rhetoric rests on a working split between what is said and how it is said. The split is artificial, since content and form never fully separate. It is a tool for analysis and practice, especially in [imitation](../rhetorical-pedagogy/imitation.md), where students kept a model's form and supplied new content, or kept the content and found a new form.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | logos/lexis |
| Latin | res/verba |
| English | content and form, matter and words |
| Related | [Rhetoric](rhetoric.md), [imitation](../rhetorical-pedagogy/imitation.md), [style](../canons-of-rhetoric/style.md), [invention](../canons-of-rhetoric/invention.md) |

## When it works and when it misfires
<!-- type: principle -->

Separating content from form helps writers see what each part of a text is doing. Treating them as truly separate misleads: changing the form of a sentence often changes what it claims. A shift from "may" to "will," or a fact moved from the first line to a footnote, alters the content even when every fact survives.

In professional writing the split works best when the facts are stored once and each document renders them for its own reader. Each rendered version still needs a check against the stored source, because a new form can add or drop a claim without anyone meaning it to.

## Example: one fact, several forms
<!-- type: example -->

A release note for engineers says: "Fixed an issue where CSV exports over 100 MB failed silently." Support needs the same content for customers, and the documentation team stores it once in a structured entry: the symptom (large exports stopped without an error), the cause (a timeout), the fix (exports now complete), the date (version 4.2, May 6) and who is affected (customers with reports over 100 MB).

From that single entry come three forms. The changelog line for developers. A support article for customers: "If your export stopped partway, try again now. Large files export normally." A sentence in the monthly newsletter.

When legal asks a month later whether any data was lost, the answer comes from the stored entry, not from comparing three documents. The content stayed put while the form changed.

## Machine rhetorics: separating content from rendering
<!-- type: machine-rhetorics -->

A team asks a model to write the customer article from the engineering release note alone. The draft repeats "fixed an issue" and adds a reassurance the engineers never made: "No data was affected." Given the structured entry instead, with fields for symptom, cause and fix, the model renders the customer form without inventing a fact, because the content was separated from the wording before generation began.

**Claim:** Structured content puts the res/verba split into practice: facts are stored once and rendered in many forms, and that is the condition for reusing them with AI.

**Grounds:** Content models in technical communication separate stored content from presentation so that one source can feed many outputs, including generated ones.

**Qualifier:** As the classical sources warn, the split is never complete: rendering changes emphasis, so check each form against the source entry.

The block below applies content and form inside a larger prompt that already states the task.

```markdown
## Principle: content and form
Render the stored content in the Reference section as the form
requested. Do not add facts.
- Use only the fields in the Reference section.
- Choose wording and order for the named reader and channel.
- If the form seems to need a fact that is not stored, list it as a
  question instead.

## Reference: stored content
[Paste the structured entry (for example: symptom, cause, fix, date, who is affected) and name the target form and reader.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "content and form," rhetoric.byu.edu. CC BY 3.0.
- Silva Rhetoricae lists no primary sources on this page. It cites Aristotle (logos/lexis), Quintilian (res/verba), Erasmus and Vives in its discussion.
