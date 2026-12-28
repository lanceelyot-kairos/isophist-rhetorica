---
id: synaloepha
title: Synaloepha
kind: term
in_set: "[[metaplasm]]"
names:
  greek: [synaloepha, synalepha, episynaloepha]
  latin: [deletio]
  english: [contraction]
description: "Omitting one of two vowels that meet at the end of one word and the start of the next."
answers_question: "What is synaloepha?"
part_of: ["[[metaplasm]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[ecthlipsis]]", "[[syncope]]", "[[synaeresis]]"]
domain: stable
status: draft
sources:
  - Isidore 1.35.5-6
  - Mosellanus a3v
  - Susenbrotus (1540) 22
  - Sherry (1550) 28
  - Peacham (1577) E3r
silva_url: https://rhetoric.byu.edu/Figures/S/synaloepha.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [synaloepha, elision, contraction, metaplasm]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Synaloepha

## What synaloepha is
<!-- type: concept -->

Synaloepha comes from the Greek for "to smear or melt together." It is also spelled synalepha, its Latin name is *deletio*, and in English it is contraction.

It omits one of two vowels that meet at the end of one word and the beginning of the next, contracting the syllables. Silva's examples: "you take th'other" and "t'illume that part of heaven" (*Hamlet* 1.1.37). Standard English contractions such as "I'm" work differently, but they share the effect of running two words into one.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | sin-a-lif'-a |
| Greek | synaloepha, synalepha, episynaloepha |
| Latin | deletio |
| English | contraction |
| Related | [Ecthlipsis](ecthlipsis.md), [syncope](syncope.md), [synaeresis](synaeresis.md) |

## When it works and when it misfires
<!-- type: principle -->

Merging words across a vowel smooths the sound and speeds the line. Written out with an apostrophe, it also tells the reader exactly how to pronounce the line. Overused, or applied to words that people do not run together in speech, the apostrophes make the line look fussy.

In scripts and dialogue, spoken contractions across words help a character sound like a real speaker. Keep them to the lines meant to sound spoken, and write instructions and narration in standard form.

## Example: natural speech in a training script
<!-- type: example -->

A customer-service training script writes a customer's line as "I'll take th'other one," so trainees hear a natural customer voice rather than a stiff one. Synaloepha omits one of two vowels that meet across words.

The script's authors want trainees to practice with customers who sound real. The agent's lines in the same script use standard spelling, so the contrast also shows the difference between how customers talk and how agents should write. Trainees report that the scenarios feel closer to real calls.

## Machine rhetorics: normalized dialogue
<!-- type: machine-rhetorics -->

Models normalize contractions across words in dialogue, which makes scripted speech sound stiff. A script that should sound natural has to specify which lines keep spoken forms.

**Claim:** Models normalize contractions across words in dialogue, which makes scripted speech sound stiff.

**Grounds:** Standard spelling is the default, even in dialogue meant to sound spoken.

The block below applies synaloepha inside a larger prompt that already states the task.

```markdown
## Principle: synaloepha
Write the customer's lines with natural spoken contractions. Write the
agent's lines in standard form.

## Reference: speakers
[Describe each speaker and their register.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "synaloepha," rhetoric.byu.edu. CC BY 3.0.
- Isidore 1.35.5-6; Mosellanus a3v ("synaloephe," "deletio"); Susenbrotus (1540) 22; Sherry (1550) 28 ("synolephe," "delecio"); Peacham (1577) E3r (cited by Silva).
