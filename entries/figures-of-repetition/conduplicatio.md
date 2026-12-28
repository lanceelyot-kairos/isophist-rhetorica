---
id: conduplicatio
title: Conduplicatio
kind: term
in_set: "[[figures-of-repetition]]"
names:
  greek: []
  latin: [conduplicatio]
  english: [doubling]
description: "The repetition of a word or words, especially in neighboring phrases or clauses, to amplify a point or show feeling."
answers_question: "What is conduplicatio, and how does it differ from other figures of word repetition?"
groups: [general, word]
part_of: ["[[figures-of-repetition]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[ploce]]", "[[epizeuxis]]", "[[diacope]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.28.38
  - Suarez 59r-v
silva_url: https://rhetoric.byu.edu/Figures/C/conduplicatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [conduplicatio, repetition, emphasis, amplification]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Conduplicatio

## What conduplicatio is
<!-- type: concept -->

Conduplicatio is a Latin word meaning "doubling," which is also its English name.

In its broad sense it names any repetition of a word or words. In its narrower sense it is the repetition of a key word in adjacent phrases or clauses, so that the second use picks up the first and presses on it.

Because the term is broad, writers have used it for figures with more precise names, especially [ploce](ploce.md) and [epizeuxis](epizeuxis.md). Silva treats it as one of the general terms for repetition. Its classic use is emotional: the repeated word carries the speaker's feeling into the next clause.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | con-du-pli-ca'-ti-o |
| Greek | None recorded |
| Latin | conduplicatio |
| English | doubling |
| Group | General terms; Repetition of words |
| Related figures | [Ploce](ploce.md), [epizeuxis](epizeuxis.md), [diacope](diacope.md) |

## How to use conduplicatio
<!-- type: task -->

1. Find the word that carries the point.
2. End one phrase or clause on it, or near it.
3. Start the next phrase by repeating it, then add something the first phrase did not say.

## When it works and when it misfires
<!-- type: principle -->

Conduplicatio works when the repeated word is the one the audience must not miss, and when the second clause adds to it. Repetition that adds nothing reads as padding.

Use it sparingly. One doubling in a paragraph lands. Three in a page start to sound like a speech.

## Example: picking up the key word
<!-- type: example -->

A company's security notice after a breach reads: "The breach exposed passwords. Passwords that many of you also use on other sites." The second sentence picks up "passwords" and adds the fact that turns a company problem into the reader's problem.

Conduplicatio repeats a key word in adjacent phrases so the second use gains emphasis. Here the repetition makes the reader stop on the word and think about their own accounts. The next line gives the action: change the password on any site that shares it. Reset rates in the first day are twice what the company saw after a previous notice that did not use the repetition.

## Machine rhetorics: deliberate repetition against repetition penalties
<!-- type: machine-rhetorics -->

Text generators are often tuned to avoid repeating words, which works against figures like conduplicatio. A model may write "The breach exposed passwords, credentials that many users..." and lose the emphasis. Asking for the key word to be repeated restores it.

**Claim:** Text generators are often tuned to avoid repeating words, which works against figures like conduplicatio.

**Grounds:** Repetition penalties and stylistic training push models toward synonyms where a writer wants the same word.

The block below applies conduplicatio inside a larger prompt that already states the task.

```markdown
## Principle: conduplicatio
Repeat the key word in the Reference section at the start of the
second sentence. Do not replace it with a synonym.
- Use the second sentence to add the fact that makes it the reader's
  concern.

## Reference: key word and fact
[Give the key word and the fact to add.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "conduplicatio," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.28.38 (cited by Silva).
