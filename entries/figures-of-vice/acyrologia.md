---
id: acyrologia
title: Acyrologia
kind: term
in_set: "[[figures-of-vice]]"
names:
  greek: [acyrologia, acirilogia]
  latin: [improprietas]
  english: [malapropism, uncouth]
description: "Using the wrong word, especially one that sounds like the intended word but means something far different."
answers_question: "What is acyrologia, and how does it differ from a pun?"
part_of: ["[[figures-of-vice]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[acyron]]", "[[catachresis]]", "[[paronomasia]]", "[[cacozelia]]"]
domain: stable
status: draft
sources:
  - Quintilian 8.2.3
  - Isidore 2.20.1
  - Susenbrotus (1540) 11-12
  - Sherry (1550) 32
  - Peacham (1577) D1r
silva_url: https://rhetoric.byu.edu/Figures/A/acyrologia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [acyrologia, malapropism, wrong word, word choice, vice]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Acyrologia

## What acyrologia is
<!-- type: concept -->

Acyrologia comes from the Greek for "speech without authority." It is also spelled *acirilogia*, its Latin name is *improprietas*, and in English it is malapropism.

It is an incorrect use of words, especially a word that sounds like the intended one but means something far different. Malapropisms are a kind of acyrologia. Silva's example is a Gary Larson cartoon in which a dog brags that it is "going to get tutored," mistaking "tutored" for "neutered."

Silva sets it beside [paronomasia](../figures-of-wordplay/paronomasia.md): both put sound-alike words in the wrong place, but the pun is deliberate and acyrologia is not. [Cacozelia](cacozelia.md) is a kind of acyrologia driven by the wish to sound learned.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ak-ir-o-lo'-gi-a |
| Greek | acyrologia, acirilogia |
| Latin | improprietas |
| English | malapropism, uncouth |
| Topic of invention | Notation and conjugates, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Acyron](acyron.md), [catachresis](catachresis.md), [paronomasia](../figures-of-wordplay/paronomasia.md), [cacozelia](cacozelia.md) |

## When it works and when it misfires
<!-- type: principle -->

A wrong word that sounds right slips past the writer and stops the reader, who now has to guess the intent. The cost rises with the stakes: in instructions or contracts, a malapropism can change what someone does. Because the wrong word is a real word, spell check passes it, and a hurried reviewer may too.

In workplace writing the usual culprits are pairs like affect and effect or principal and principle. A short list of known sound-alikes on a pre-publish checklist catches many of them.

## Example: a sound-alike that changes the meaning
<!-- type: example -->

A product team's release note says: "This update will effect all users on the legacy plan." The writer meant "affect," that the update will change things for those users. A careful reader might take "effect" to mean the update will bring those users into being, or at least will wonder whether the writer checked anything else.

Acyrologia is using a word that sounds like the intended one and means something different. The cost here is small but real: in a note about billing changes, readers trust the facts less when the words are wrong. The editor adds "affect/effect" to the team's pre-publish checklist, along with "complement/compliment" and "principal/principle."

## Machine rhetorics: plausible wrong terms
<!-- type: machine-rhetorics -->

Models make fewer sound-alike errors than human typists but can produce plausible wrong terms in technical contexts, such as "deprecate" where "depreciate" is meant, or a product name close to the real one. These errors survive spell check, so they need a human read.

**Claim:** Models make fewer sound-alike errors than human typists but can produce plausible wrong terms in technical contexts.

**Grounds:** Errors that are real words survive spell check and read naturally.

The block below applies acyrologia inside a larger prompt that already states the task.

```markdown
## Principle: acyrologia
Check the draft for words that sound like the intended word but mean
something else, especially in the term list in the Reference section.
- Quote each suspected error and give the correct word.

## Reference: terms
[List the technical terms and names that must be exact.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "acyrologia," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 8.2.3 ("improprietas"); Isidore 2.20.1; Susenbrotus (1540) 11-12 ("acyrologia," "acyron"); Sherry (1550) 32 ("acyrologia," "improprietas"); Peacham (1577) D1r (cited by Silva).
