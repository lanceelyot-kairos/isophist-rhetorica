---
id: syncope
title: Syncope
kind: term
in_set: "[[metaplasm]]"
names:
  greek: [syncope]
  latin: [concisio]
  english: [cutting from the midst]
description: "Cutting letters or syllables from the middle of a word."
answers_question: "What is syncope?"
part_of: ["[[metaplasm]]"]
precedes: []
follows: []
opposes: ["[[epenthesis]]"]
prepares_for: []
employs: []
related: ["[[epenthesis]]", "[[apocope]]", "[[synaloepha]]"]
domain: stable
status: draft
sources:
  - Isidore 1.35.3
  - Mosellanus a3v
  - Susenbrotus (1540) 20
  - Sherry (1550) 27
  - Wilson (1560) 202
  - Peacham (1577) E2v
silva_url: https://rhetoric.byu.edu/Figures/S/syncope.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [syncope, contraction, dropped syllable, metaplasm]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Syncope

## What syncope is
<!-- type: concept -->

Syncope comes from the Greek for "striking off together." Its Latin name is *concisio*, and in English it is "cutting from the midst."

It cuts letters or syllables from the middle of a word. Silva's examples: "libary" for "library," and Shakespeare's "o'er" for "over" (*The Winter's Tale* 2.3.128) and "O'ermaster't" (*Hamlet* 1.5.140). Its opposite is [epenthesis](epenthesis.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | sin'-ko-pee |
| Greek | syncope |
| Latin | concisio |
| English | cutting from the midst |
| Related | [Epenthesis](epenthesis.md), [apocope](apocope.md), [synaloepha](synaloepha.md) |

## When it works and when it misfires
<!-- type: principle -->

Syncope compresses a word to fit a meter or to match how people talk. Poets use it for rhythm. In formal prose the shortened form reads as either archaic ("o'er") or careless ("libary").

In lyrics, jingles and scripts for performers, an apostrophe shows where the cut falls and tells readers it is deliberate. Copy meant to be read or searched spells the word in full.

## Example: a cut syllable marked for the singer
<!-- type: example -->

A radio jingle sings "ev'ry day" as two syllables to fit the beat. The printed script keeps the apostrophe so the singer knows where the cut falls.

Syncope removes letters or syllables from the middle of a word. In lyrics and verse, it fits words to rhythm. The apostrophe is an instruction to the performer, and it also tells anyone reading the script that the shortening is deliberate. The web version of the ad copy spells "every day" in full.

## Machine rhetorics: syncope and pronunciation guides
<!-- type: machine-rhetorics -->

Text-to-speech systems read syncopated spellings unpredictably. Some pronounce "ev'ry" correctly and some do not. Scripts for synthesized speech should use the system's pronunciation markup rather than apostrophes.

**Claim:** Text-to-speech systems read syncopated spellings unpredictably.

**Grounds:** Apostrophes that guide a human singer may not guide a speech system.

The block below applies syncope inside a larger prompt that already states the task.

```markdown
## Principle: syncope
For human performers, mark cut syllables with apostrophes. For
synthesized speech, use the system's pronunciation markup.

## Reference: performer
[Say whether the script is for a person or a speech system.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "syncope," rhetoric.byu.edu. CC BY 3.0.
- Isidore 1.35.3; Mosellanus a3v ("syncope," "concisio"); Susenbrotus (1540) 20; Sherry (1550) 27 ("syncope," "consicio"); Wilson (1560) 202 ("cutting from the midst"); Peacham (1577) E2v (cited by Silva).
