---
id: dianoea
title: Dianoea
kind: term
in_set: "[[figures-of-dialogue]]"
names:
  greek: [dianoea]
  latin: []
  english: [animated dialogue]
description: "Developing an argument through animated questions and answers."
answers_question: "What is dianoea?"
part_of: ["[[figures-of-dialogue]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[anthypophora]]", "[[sermocinatio]]", "[[communicatio]]"]
domain: stable
status: draft
sources:
  - Bullinger 959
silva_url: https://rhetoric.byu.edu/Figures/D/dianoea.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [dianoea, animated dialogue, question and answer, argument]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Dianoea

## What dianoea is
<!-- type: concept -->

Dianoea is Greek for "a revolving in the mind." In English it is called animated dialogue.

It develops an argument through animated questions and answers. It is sometimes treated as simply the equivalent of [anthypophora](../figures-of-refutation/anthypophora.md), asking and answering one's own questions. The difference, where there is one, is scale and liveliness: dianoea carries a whole stretch of argument as a dialogue, often with changes of voice in [delivery](../canons-of-rhetoric/delivery.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | di-a-noe'-a |
| Greek | dianoea |
| Latin | None recorded |
| English | animated dialogue |
| See also | Rhetorical questions: [erotema](../figures-of-refutation/erotema.md) |
| Canon | [Delivery](../canons-of-rhetoric/delivery.md) |
| Related | [Anthypophora](../figures-of-refutation/anthypophora.md), [sermocinatio](../figures-of-amplification/sermocinatio.md), [communicatio](communicatio.md) |

## When it works and when it misfires
<!-- type: principle -->

Arguing in questions and answers anticipates what the audience is thinking and makes the reasoning easy to follow. It becomes tiresome when every point is staged as a question no one asked. The questions also have to come in an order that builds, or the exchange turns into a list with question marks.

In professional writing dianoea fits FAQ pages, help articles and sales pages. Take the questions from what readers actually ask, put them in the order a reader would reach a decision, and answer each one directly.

## Example: an FAQ that builds an argument
<!-- type: example -->

A small accounting software company rewrites its FAQ page. The old version listed thirty questions in the order support had received them. The new one is dianoea in print: each question is one a reader actually has, and the answers build an argument for switching, in order. "What does it do?" "Will it work with my bank?" "How long does setup take?" "What happens to my old records?" "What does it cost to switch?" "Can I leave if it doesn't work for me?"

Each answer is two or three sentences and leads to the next question. A reader who starts at the top is walked from curiosity to commitment. Conversions from the FAQ page rise by a third after the change.

## Machine rhetorics: questions that match queries
<!-- type: machine-rhetorics -->

Content written as real questions with direct answers matches how people query answer engines. A model asked for an FAQ tends to invent questions in the company's voice ("Why is our product the best choice?"). Supplying real questions from support logs keeps the dianoea honest and the answers retrievable.

**Claim:** Question-and-answer structure helps retrieval systems as well as readers.

**Grounds:** Content written as real questions and direct answers matches how people query answer engines, which is one reason FAQ structure is common in content written for AI retrieval.

**Qualifier:** The questions have to be the reader's, taken from real queries, for the structure to help.

The block below applies dianoea inside a larger prompt that already states the task.

```markdown
## Principle: dianoea
Write the content as a sequence of the questions in the Reference
section, each answered directly.
- Use the questions as given, in the order that builds toward a
  decision.
- Answer each in two or three sentences, starting with the direct
  answer.
- Do not invent questions.

## Reference: real questions
[Paste questions from support tickets, search logs or sales calls.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "dianoea," rhetoric.byu.edu. CC BY 3.0.
- Bullinger 959 (cited by Silva).
