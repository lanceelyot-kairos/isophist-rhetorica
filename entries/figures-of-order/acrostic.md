---
id: acrostic
title: Acrostic
kind: term
in_set: "[[figures-of-order]]"
names:
  greek: [acrostichis, parastichis]
  latin: []
  english: [acrostic]
description: "Arranging the first letters of successive lines to spell a word or follow the alphabet."
answers_question: "What is an acrostic?"
part_of: ["[[figures-of-order]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[alliteration]]", "[[anaphora]]", "[[abecedarian]]"]
domain: stable
status: draft
sources:
  - Bullinger 180-188
silva_url: https://rhetoric.byu.edu/Figures/A/acrostic.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [acrostic, abecedarian, first letters, mnemonic]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Acrostic

## What acrostic is
<!-- type: concept -->

Acrostic comes from the Greek for "end of a row." Its Greek names are *acrostichis* and *parastichis*.

It arranges the first letters of successive lines so they spell a word or run through the alphabet (an [abecedarian](abecedarian.md)). Silva's three-line example spells "YES." The figure is related to [alliteration](../figures-of-repetition/alliteration.md) and [anaphora](../figures-of-repetition/anaphora.md), which also work at the start of words or lines.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a-cros'-tik |
| Greek | acrostichis, parastichis |
| Latin | None recorded |
| English | acrostic |
| Related | [Alliteration](../figures-of-repetition/alliteration.md), [anaphora](../figures-of-repetition/anaphora.md) |

## When it works and when it misfires
<!-- type: principle -->

Acrostics are a memory device as much as an ornament. The spelled word gives readers one cue that brings back the whole sequence. The figure misfires when the word comes first and the content is bent to fit it, so a step gets added, dropped or reworded for the sake of a letter.

Professional writing uses acrostics as acronyms for procedures and checklists, where the spelled word helps people recall the steps. Keep one only if every step is real and in the right order without it.

## Example: a word down the margin
<!-- type: example -->

A support team writes its escalation procedure so the first letters spell SAFE: Stop and read the full ticket. Assess the customer's impact. Fix what you can in the first reply. Escalate anything you cannot fix within an hour.

The acrostic gives new staff a word to remember, and the word itself fits the purpose of the procedure. It works because each step is real and in the right order. The team rewrote the procedure first and found the word second. An earlier attempt to make the steps spell HELP forced in a step ("Listen empathetically") that no one could define.

## Machine rhetorics: forced acronyms
<!-- type: machine-rhetorics -->

Models generate acrostic acronyms easily, and many are forced to fit the word. A model asked to make a procedure spell a word will bend the steps to fit. An acronym is worth keeping only if each step would survive without it.

**Claim:** Models generate acrostic acronyms easily, and many are forced to fit the word.

**Grounds:** An acronym is worth keeping only if each step would stand on its own without it.

The block below applies acrostic inside a larger prompt that already states the task.

```markdown
## Principle: acrostic
Check whether the real steps in the Reference section, in their
correct order, can spell a short word.
- Do not change the steps or their order to fit a word.
- If no word fits, say so.

## Reference: steps
[List the real steps in order.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "acrostic," rhetoric.byu.edu. CC BY 3.0.
- E. W. Bullinger, *Figures of Speech Used in the Bible*, 180-188 (cited by Silva).
