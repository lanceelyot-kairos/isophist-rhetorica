---
id: taxis
title: Taxis
kind: term
in_set: "[[figures-of-division]]"
names:
  greek: [taxis]
  latin: []
  english: [arrangement, order]
description: "Dividing a subject into its components or attributes."
answers_question: "What is taxis as a figure of division?"
part_of: ["[[figures-of-division]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[distributio]]", "[[enumeratio]]", "[[merismus]]", "[[topic-division]]", "[[arrangement]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/T/taxis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [taxis, arrangement, attributes, subject and adjuncts]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Taxis

## What taxis is
<!-- type: concept -->

Taxis comes from the Greek for "arrangement" or "order," which are also its English names.

It divides a subject into its components or attributes. Silva connects it to the topic of [subject and adjuncts](../topics-of-invention/topic-division.md) and to [arrangement](../canons-of-rhetoric/arrangement.md), the canon. Silva's page is brief and gives no example or sources.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | tax'-is |
| Greek | taxis |
| Latin | None recorded |
| English | arrangement, order |
| Topic of invention | Subject and adjuncts, under division in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Distributio](distributio.md), [enumeratio](../figures-of-amplification/enumeratio.md), [merismus](merismus.md) |

## When it works and when it misfires
<!-- type: principle -->

Before a writer can arrange a subject, the subject has to be divided into parts that can be put in order. Taxis names that first move. It works when the parts match what the reader needs to know or decide. It misfires when the writer divides the subject by habit, using the attributes everyone mentions instead of the ones that matter here.

In workplace writing taxis shapes product pages, specification sheets and comparison tables. Choose the attributes by the reader's decision and order them by importance to it.

## Example: dividing a product by the reader's decision
<!-- type: example -->

An electronics retailer's product page for a laptop once opened with a paragraph of marketing copy. The revision uses taxis, dividing the subject into its attributes: weight, battery life, screen, ports, price. Each gets its own row, with the number first and a one-line explanation after.

The order follows what buyers in this category decide on most, according to the retailer's search data: weight and battery life for this ultralight model. A reader comparing three laptops can find the one attribute they care about without reading anything else. Taxis here is both division and [arrangement](../canons-of-rhetoric/arrangement.md), which is why Silva connects it to the canon.

## Machine rhetorics: the most-discussed attributes
<!-- type: machine-rhetorics -->

A model asked to describe a laptop divides it into the attributes most often discussed in reviews: processor, RAM, storage. For a buyer choosing an ultralight laptop, weight and battery life matter more. Naming the reader's decision in the prompt changes which attributes a model chooses.

**Claim:** Models divide a subject into the attributes most often discussed, not the ones the reader needs.

**Grounds:** Naming the reader's decision in the prompt changes which attributes a model chooses.

The block below applies taxis inside a larger prompt that already states the task.

```markdown
## Principle: taxis
Divide the subject into the attributes that matter for the reader's
decision in the Reference section.
- Order attributes by importance to that decision.
- Give each attribute its value first, then one line of explanation.

## Reference: subject and decision
[Describe the subject, the reader and what they are deciding.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "taxis," rhetoric.byu.edu. CC BY 3.0.
- Silva lists no primary sources for this page.
