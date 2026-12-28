---
id: acoloutha
title: Acoloutha
kind: term
in_set: "[[figures-of-substitution]]"
names:
  greek: [acoloutha]
  latin: []
  english: [reciprocal substitution]
description: "Substituting a word with another close enough in meaning that each could replace the other."
answers_question: "What is acoloutha?"
part_of: ["[[figures-of-substitution]]"]
precedes: []
follows: []
opposes: ["[[anacoloutha]]"]
prepares_for: []
employs: []
related: ["[[metaphor]]", "[[anthimeria]]", "[[substitution]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/A/~acoloutha.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [acoloutha, reciprocal substitution, synonym, substitution]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Acoloutha

## What acoloutha is
<!-- type: concept -->

Acoloutha comes from the Greek *acolouthos*, "following, attending upon." In English it is called reciprocal substitution.

It replaces one word with another whose meaning is close enough that the first could in turn replace the second. Silva says it is best understood against its opposite, [anacoloutha](anacoloutha.md), the non-reciprocal substitution. Silva files both under [figures of substitution](figures-of-substitution.md) and the general strategy of [substitution](../general-strategies/substitution.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | acoloutha |
| Latin | None recorded |
| English | reciprocal substitution |
| Related | [Metaphor](../figures-of-comparison/metaphor.md), [anthimeria](anthimeria.md) |

## When it works and when it misfires
<!-- type: principle -->

A reciprocal substitution varies the wording without changing the claim, which can relieve repetition. It misfires when the two words are not quite interchangeable, so the claim shifts a little with each swap.

In technical writing it can also confuse readers who assume a new word means a new thing. A style guide or term list settles which words may trade places and which must stay fixed.

## Example: a style rule on reciprocal substitutes
<!-- type: example -->

A software company's style guide allows "start" and "begin" as reciprocal substitutes in narrative text, since each can replace the other with no change in meaning. It bans swapping "account" and "profile," because readers of the help center take them as two different things in the product.

Acoloutha replaces a word with a close synonym that could in turn replace it. The figure is harmless when the words really are interchangeable, as start and begin are. In technical writing, it becomes a problem when the reader is tracking terms: a reader who sees "profile" in step 3 and "account" in step 4 assumes two screens.

## Machine rhetorics: elegant variation
<!-- type: machine-rhetorics -->

Models practice acoloutha constantly, varying terms for style. This elegant variation is a known tell, and in technical text it confuses readers who track terms. A term list in the prompt prevents most of it.

**Claim:** Models practice acoloutha constantly, varying terms for style.

**Grounds:** This elegant variation is a known tell, and in technical text it confuses readers who track terms.

The block below applies acoloutha inside a larger prompt that already states the task.

```markdown
## Principle: acoloutha
Use each term in the Reference section consistently. Do not substitute
synonyms for product terms.
- Use the exact term each time.
- Vary only words outside the term list.

## Reference: term list
[List the product terms that must not vary.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "acoloutha," rhetoric.byu.edu. CC BY 3.0.
- Silva gives a definition and contrasts it with anacoloutha.
