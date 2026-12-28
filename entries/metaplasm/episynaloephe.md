---
id: episynaloephe
title: Episynaloephe
kind: term
in_set: "[[metaplasm]]"
names:
  greek: [episynaloephe, episynaloepha]
  latin: [conglutinatio]
  english: [blending syllables]
description: "Blending two syllables into one, instead of dropping one of two neighboring vowels."
answers_question: "What is episynaloephe?"
part_of: ["[[metaplasm]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[synaloepha]]", "[[synaeresis]]", "[[syncope]]", "[[ecthlipsis]]", "[[diaeresis]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/E/episynaloephe.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [episynaloephe, conglutinatio, metaplasm, syllables, meter]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Episynaloephe

## What episynaloephe is
<!-- type: concept -->

Episynaloephe comes from the Greek *synaleiphein*, "to smear or melt together." It is also spelled episynaloepha, and its Latin name is *conglutinatio*.

It blends two syllables into one, rather than simply omitting one of two neighboring vowels, which is [synaloepha](synaloepha.md). It is the opposite of [diaeresis](../figures-of-division/diaeresis.md), the division of one syllable into two, and a kind of [metaplasm](metaplasm.md). One example comes from Vergil's *Georgics*, where a word is pronounced with one fewer syllable to fit the meter. In English verse it overlaps with [synaeresis](synaeresis.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ep'-i-sin-a-lif'-a |
| Greek | episynaloephe, episynaloepha |
| Latin | conglutinatio |
| English | blending syllables |
| Related | [Synaloepha](synaloepha.md), [synaeresis](synaeresis.md), [syncope](syncope.md), [ecthlipsis](ecthlipsis.md) |

## When it works and when it misfires
<!-- type: principle -->

Merging syllables tightens rhythm to fit a meter or a speaking pace. It misfires when the blend makes a word hard to recognize, or when a casual sound lands in a formal document.

In prose it shows up as natural contraction, which signals register as much as rhythm. Voice scripts and help text can use contractions for a conversational tone, while contracts and policies usually keep the full forms.

## Example: contractions for a conversational voice
<!-- type: example -->

A script for a voice assistant writes "you're all set" rather than "you are all set." The contraction blends two syllables into one, and the synthesized voice keeps a conversational rhythm instead of sounding like a form letter.

Episynaloephe melts two syllables together. In voice scripts, contractions matter more than in print, because a speech system reads exactly what is written. The design team tests both versions with users, who rate the contracted version as friendlier and clearer.

## Machine rhetorics: contractions track register
<!-- type: machine-rhetorics -->

Contraction choices in generated text track register settings more than rhythm. A model asked for formal tone avoids contractions even in voice scripts where they would sound natural. Scripts for speech should specify contractions directly.

**Claim:** Contraction choices in generated text track register settings more than rhythm.

**Grounds:** Formal tone settings suppress contractions even where speech would use them.

The block below applies episynaloephe inside a larger prompt that already states the task.

```markdown
## Principle: episynaloephe
For voice scripts, use contractions wherever a person would naturally
use them in speech.

## Reference: script
[Paste the script.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "episynaloephe," rhetoric.byu.edu. CC BY 3.0.
- Silva gives a definition and an example from Vergil's *Georgics*.
