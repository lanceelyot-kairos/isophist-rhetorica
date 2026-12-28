---
id: memory
title: Memory
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: [mneme]
  latin: [memoria]
  english: [memory]
description: "The canon concerned with holding material in mind, from memorizing a speech to storing commonplaces for later use."
answers_question: "What is memory as a canon, and why is it more than memorization?"
position: 4
part_of: ["[[canons-of-rhetoric]]"]
precedes: ["[[delivery]]"]
follows: ["[[style]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[invention]]", "[[kairos]]", "[[copia]]"]
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.7
  - Cicero, De Oratore 2.86-88
  - Quintilian 3.3.10
silva_url: https://rhetoric.byu.edu/Canons/Memory.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [memory, memoria, mnemonics, commonplace books, knowledge management]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Memory

## What memory is
<!-- type: concept -->

Memory is *mneme* in Greek and *memoria* in Latin.

It seems at first to be about mnemonics for memorizing a speech. The *Rhetorica ad Herennium* calls it the "treasury of things invented," which links it to [invention](invention.md): orators stored up commonplaces and material to draw on when an occasion called for it. Memory therefore served improvisation as much as recitation, and connects to [kairos](../encompassing-terms/kairos.md) and [copia](../rhetorical-pedagogy/copia.md).

Silva adds that memory invites attention to the audience's memory too, served by figures such as vivid description and enumeration ([enumeratio](../figures-of-amplification/enumeratio.md)). Along with [delivery](delivery.md), memory has often been left out of rhetoric.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | mneme |
| Latin | memoria |
| English | memory |
| Related | [Invention](invention.md), [kairos](../encompassing-terms/kairos.md), [copia](../rhetorical-pedagogy/copia.md) |

## When it works and when it misfires
<!-- type: principle -->

A speaker or writer can only use what they have stored and can find. Memory misfires when the store grows stale, or when nobody can find what is in it.

Memory is the canon of preparation over time, not just before one speech. In workplace writing it takes the form of answer libraries, style guides and reusable content that a team keeps current.

## Example: a support team's answer library
<!-- type: example -->

A support team handles 200 tickets a day about a billing product. Early on, each agent wrote every reply from scratch, and customers got five different explanations of the same proration rule. The team lead starts a shared library: tested answers to the twenty most common questions, a few paragraphs explaining proration with a worked example, approved phrasings for refunds and a list of what never to promise.

Six months later a new kind of question arrives when the company changes tax rules in one region. An agent assembles a reply in minutes from stored pieces: the proration example, the refund phrasing and a new paragraph that then goes back into the library.

The library is the team's canon of memory. It does not just help agents recite. It lets them improvise well when something new comes in.

## Machine rhetorics: memory outside the writer
<!-- type: machine-rhetorics -->

A company connects its support assistant to the answer library. A customer asks about the regional tax change, and the assistant answers well, because the agent added the new paragraph last week. A customer asks about a discount program that ended in March, and the assistant describes it as current, because nobody removed the old entry. What the store holds sets what the system can say.

**Claim:** Retrieval-based AI systems externalize the canon of memory: what the system has stored and can retrieve sets what it can say.

**Grounds:** Retrieval-augmented generation pulls stored documents into a prompt at the moment of writing, much as an orator drew on stored commonplaces. The quality of the store limits the output.

**Qualifier:** A good store limits errors only if someone keeps it current.

The block below applies memory inside a larger prompt that already states the task.

```markdown
## Principle: memory
Answer only from the stored material in the Reference section, as an
orator draws on stored commonplaces.
- Use the stored phrasing where it fits; adapt it to this question.
- If the stored material does not cover the question, say so instead
  of inventing an answer.
- Flag any stored item that looks out of date.

## Reference: stored material
[Paste the approved answers, examples and phrasings for this subject.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "memory," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.7; *De Oratore* 2.86-88; Quintilian 3.3.10 (cited by Silva).
