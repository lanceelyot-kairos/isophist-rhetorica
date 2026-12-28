---
id: epexegesis
title: Epexegesis
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: [epexegesis]
  latin: []
  english: [explanation, that is to say]
description: "Interpreting what one has just said, often signaled by \"that is to say.\""
answers_question: "What is epexegesis?"
part_of: ["[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[correctio]]", "[[metabasis]]", "[[appositio]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) T1r
silva_url: https://rhetoric.byu.edu/Figures/E/epexegesis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [epexegesis, explanation, gloss, that is]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Epexegesis

## What epexegesis is
<!-- type: concept -->

Epexegesis comes from the Greek for "explaining in addition." Its English name is explanation.

It interprets what one has just said, a kind of self-glossing usually signaled by "that is to say." Silva's example coins a phrase ("the bamboo curtain") and immediately explains it.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ep-ex-e-ge'-sis |
| Greek | epexegesis |
| Latin | None recorded |
| English | explanation, that is to say |
| Related | [Correctio](correctio.md), [metabasis](metabasis.md), [appositio](../figures-of-interruption/appositio.md) |

## When it works and when it misfires
<!-- type: principle -->

Explaining a term on the spot keeps a reader from stalling on it. It condescends when the term needed no explanation, and it confuses when the gloss is harder to follow than the term.

In technical writing, epexegesis is how jargon gets defined without a glossary. With mixed readers, gloss a term by what the reader can do or will see, and give specialists their detail in a separate sentence.

## Example: a gloss for mixed readers
<!-- type: example -->

A software company's release notes go to both IT administrators and end users. One release adds single sign-on. The draft says: "This release adds SSO via SAML 2.0."

Administrators know exactly what that means. Half the end users do not.

The writer adds epexegesis: "This release adds SSO, that is, the option to sign in with your company account instead of a separate password. Administrators can enable it under Security (SAML 2.0 supported)."

The gloss follows the acronym and says what it means for the user. The technical detail moves to a sentence addressed to the people who need it. Neither reader is slowed down much, and each gets the part that matters to them.

## Machine rhetorics: glossing the obvious
<!-- type: machine-rhetorics -->

A model asked for release notes glosses "dashboard" ("your main screen showing key information") and leaves "SAML" and "SCIM" bare. Without knowing the audience, it cannot tell which terms need epexegesis. Naming the reader and what that reader already knows lets it decide.

**Claim:** Models gloss terms inconsistently: explaining the obvious and leaving specialist terms bare.

**Grounds:** Naming the audience in the prompt is what lets a model decide where epexegesis is needed.

The block below applies epexegesis inside a larger prompt that already states the task.

```markdown
## Principle: epexegesis
Gloss any term the reader in the Reference section may not know, right
after the term, with "that is" or a similar phrase.
- Gloss in terms of what the reader can do or will see.
- Do not gloss terms the reader already uses.
- Put technical detail for specialists in a separate sentence
  addressed to them.

## Reference: readers
[Describe each reader group and the terms they already know.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "epexegesis," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) T1r (cited by Silva).
