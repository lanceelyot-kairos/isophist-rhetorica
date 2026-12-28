---
id: rhetorical-analysis
title: Rhetorical analysis
kind: term
in_set: "[[rhetorical-pedagogy]]"
names:
  greek: []
  latin: [analysis]
  english: [rhetorical analysis, analysis of models]
description: "Close reading of model texts for their grammar, arguments, figures and arrangement, as preparation for imitation."
answers_question: "What did rhetorical analysis look for in a model text, and why?"
part_of: ["[[rhetorical-pedagogy]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[imitation]]", "[[rhetorical-exercises]]", "[[content-and-form]]", "[[topics-of-invention]]"]
domain: stable
status: draft
sources:
  - Burton 1994
  - Quintilian 1.8, 10.1
  - Erasmus, De copia
silva_url: https://rhetoric.byu.edu/Pedagogy/Rhetorical_Analysis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [analysis, close reading, models, commonplace book, copybook]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Rhetorical analysis

## What rhetorical analysis is
<!-- type: concept -->

Rhetorical analysis, in Latin *analysis*, is also called the analysis of models.

Within [rhetorical pedagogy](rhetorical-pedagogy.md), analysis of strong models made intelligent [imitation](imitation.md) possible. It is the counterpart of genesis, composing one's own work. It starts with choosing the model, with an eye to content and especially to style (see [content and form](../encompassing-terms/content-and-form.md)).

Much ancient and Renaissance criticism was really an argument over which authors deserved imitating. Demosthenes in Greek and Cicero in Latin stayed at the center.

A passage could be read three ways. Grammatically, students parsed it into parts of speech and checked agreement. Logically, they traced its arguments and [topics of invention](../topics-of-invention/topics-of-invention.md). Rhetorically, they named its tropes and figures, its [arrangement](../canons-of-rhetoric/arrangement.md), its rhythm and its style.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | analysis |
| English | rhetorical analysis, analysis of models |
| Three modes | Grammatical (parsing), logical (arguments and topics), rhetorical (figures, arrangement, rhythm, style) |
| Tools | Marked texts; copybooks divided into form and content or into commonplace headings |
| Related | [Imitation](imitation.md), [rhetorical exercises](rhetorical-exercises.md), [content and form](../encompassing-terms/content-and-form.md), [topics of invention](../topics-of-invention/topics-of-invention.md) |

## How to use rhetorical analysis
<!-- type: task -->

1. Choose a model worth imitating for the job at hand.
2. Read it once grammatically: how are the sentences built?
3. Read it again logically: what are the claims and where do the arguments come from?
4. Read it a third time rhetorically: name the figures, the arrangement and the rhythm.
5. Copy noteworthy passages into a notebook under form or content headings, ready for reuse.

## When it works and when it misfires
<!-- type: principle -->

Analysis pays off only when it feeds composing. Naming a figure is useful because the name lets a student find and use it again, which is why the copybook mattered as much as the marked text. Analysis misfires when it becomes an end in itself, producing labels and lists that never reach the student's own drafts.

In a workplace, studying strong documents pays off when the writer turns what they found into a pattern for the next draft. The order of information in a release note that readers praised is worth more as a template than as a set of observations.

## Example: marking up a strong model
<!-- type: example -->

A team lead hands a junior writer three release notes that the support team praised. The writer marks each one: a one-line summary first, the affected users named in the second sentence, the steps to take as a numbered list and no more than one sentence of background. The writer then drafts the next release note in the same pattern.

Rhetorical analysis of strong models makes intelligent [imitation](imitation.md) possible. The junior writer could have copied the release notes. Marking them shows why they work, which lets the writer handle a release that looks nothing like the models. The writer's first release note needs two edits instead of the usual ten.

## Machine rhetorics: models as analysts
<!-- type: machine-rhetorics -->

Language models are useful rhetorical analysts as long as the writer supplies the vocabulary. Asking a model to "analyze this release note" gets a general summary. Asking it to identify the order of information, the audience named and the information types used gets an analysis the writer can apply.

**Claim:** Language models are useful rhetorical analysts as long as the writer supplies the vocabulary.

**Grounds:** Asking a model to "analyze this text" yields generic praise. Asking it to identify the figures, the [topics of invention](../topics-of-invention/topics-of-invention.md) and the arrangement, using the names in this collection, yields an analysis the writer can check and reuse. The named terms work like the old copybook headings, giving the output a structure.

The block below applies rhetorical analysis inside a larger prompt that already states the task.

```markdown
## Principle: rhetorical analysis
Analyze the model text in the Reference section using the terms given.
- Identify the order of information, the audience addressed and the
  information type of each part.
- Say what a writer should imitate.

## Reference: model text and terms
[Paste the model text and the analytical terms to use.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "rhetorical analysis," rhetoric.byu.edu. CC BY 3.0.
