---
id: diastole
title: Diastole
kind: term
in_set: "[[metaplasm]]"
names:
  greek: [diastole, ectasis]
  latin: [extensio]
  english: [lengthening]
description: "Lengthening a vowel or syllable beyond its usual length, often for meter."
answers_question: "What is diastole?"
part_of: ["[[metaplasm]]"]
precedes: []
follows: []
opposes: ["[[systole]]"]
prepares_for: []
employs: []
related: ["[[systole]]"]
domain: stable
status: draft
sources:
  - Mosellanus a3v
  - Susenbrotus (1540) 22
  - Sherry (1550) 27
  - Peacham (1577) E3r
silva_url: https://rhetoric.byu.edu/Figures/D/diastole.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [diastole, ectasis, lengthened syllable, meter, metaplasm]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Diastole

## What diastole is
<!-- type: concept -->

Diastole comes from the Greek for "placing apart." It is also called ectasis in Greek and *extensio* in Latin, and in English it is lengthening.

It lengthens a vowel or syllable beyond its usual length. It is often done for meter and in English can shift the stress. Silva's example is "serviceable" in *King Lear* (4.6.251), where the normally short third syllable takes the beat of the line. Its opposite is [systole](systole.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | di-as'-to-lee |
| Greek | diastole, ectasis |
| Latin | extensio |
| English | lengthening |
| Related | [Systole](systole.md) |

## When it works and when it misfires
<!-- type: principle -->

Lengthening a syllable slows the line and puts weight on it. Used too often, or on a word that carries no weight, the stretch sounds mannered.

In speech and voice work, a stretched word ("so-o-o close") does the same thing for emphasis. A voice script has to mark the lengthening, because whoever reads the script will not add it unless the script says so.

## Example: a lengthened syllable in a voice script
<!-- type: example -->

A narration script for an app's loading screen marks "almost there" with a lengthened "al-most" for the voice actor, so listeners feel the wait before the confirmation. The stretched syllable buys a moment.

Diastole lengthens a syllable beyond its usual length. In audio, it gives timing and feeling to a phrase. The script marks it with a hyphen and a note, because a voice actor or a speech system will not stretch it unless told. User testing finds the loading screen feels shorter with the lengthened phrase than with a silent progress bar.

## Machine rhetorics: marking length for speech systems
<!-- type: machine-rhetorics -->

Speech systems lengthen syllables only when the script marks it. A writer preparing audio should mark any intended lengthening with the markup the system supports.

**Claim:** Speech systems lengthen syllables only when the script marks it.

**Grounds:** Text-to-speech applies default timing unless the script specifies otherwise.

The block below applies diastole inside a larger prompt that already states the task.

```markdown
## Principle: diastole
Mark the syllable in the Reference section for lengthening, using the
speech markup the system supports.

## Reference: phrase and system
[Give the phrase and the speech system.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "diastole," rhetoric.byu.edu. CC BY 3.0.
- Mosellanus a3v ("ectasis"); Susenbrotus (1540) 22 ("diastole," "ectasis"); Sherry (1550) 27 ("ectasis," "extensio"); Peacham (1577) E3r (cited by Silva).
