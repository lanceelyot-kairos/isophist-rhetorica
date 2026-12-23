---
id: alliteration
title: Alliteration
kind: term
in_set: "[[figures-of-repetition]]"
names:
  greek: []
  latin: [alliteratio]
  english: [figure of like letter]
description: "The repetition of the same letter or sound in nearby words, most often their opening consonants."
answers_question: "What is alliteration, and when does it help rather than distract?"
groups: [sound]
part_of: ["[[figures-of-repetition]]"]
precedes: []
follows: []
opposes: []
contrasts_with: ["[[assonance]]", "[[consonance]]"]
prepares_for: []
employs: []
related: ["[[homoioteleuton]]"]
domain: stable
status: draft
sources:
  - Giovanni Pontano, coinage of alliteratio (1519), as reported by Silva
silva_url: https://rhetoric.byu.edu/Figures/A/alliteration.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [alliteration, sound, initial consonants, headlines]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Alliteration

## What alliteration is
<!-- type: concept -->

Alliteration repeats a sound across nearby words, usually the first consonant: "bigger, bolder, brighter." The ear catches the pattern and groups the words together, which makes a phrase easier to remember.

The term is younger than most in this collection. Silva reports that Giovanni Pontano coined "alliteratio" in 1519. Today the word usually means repeated initial consonants. Pushed to the point where nearly every word shares a sound, alliteration becomes [paroemion](paroemion.md), which older rhetoric treated as a vice.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | al-lit'-er-a'-tion |
| Greek | None recorded |
| Latin | alliteratio |
| English | figure of like letter |
| Group | Repetition of letters, syllables and sounds |
| Related figures | [Paroemion](paroemion.md), [assonance](assonance.md), [consonance](consonance.md) |

## How to use alliteration
<!-- type: task -->

1. Pick the two or three words that matter most in the phrase.
2. Look for wording that lets them share an opening sound.
3. Read the phrase aloud and cut any alliterating word that only fills the pattern.

## When it works and when it misfires
<!-- type: principle -->

Alliteration helps when it binds words that belong together: the parts of a slogan, a section title, a list of three. It hurts when the pattern chooses the words instead of the meaning. If a word is there only because it starts with the right letter, the reader will notice.

## Example: a changelog heading that groups two fixes
<!-- type: example -->

A product team writes release notes for an update to its search feature. Two changes matter to users: filters now load in half the time, and the app no longer freezes when a filter returns thousands of results. The heading reads "Faster filters, fewer freezes."

The shared f ties the two improvements together and makes the heading easy to recall when a user asks support "what changed in the last update?" It works because both words carry facts, and the body under the heading gives the numbers. An earlier draft, "Fantastic, fabulous filter features," also alliterated, and said nothing a user could check.

## Machine rhetorics: the alliterative headline
<!-- type: machine-rhetorics -->

Alliteration is a common marker of machine-generated marketing and headline copy. Prompts asking for "catchy" headings push models toward it whether or not the words carry information. The test is whether each alliterating word names a fact.

**Claim:** Alliteration is a common marker of machine-generated marketing and headline copy.

**Grounds:** Prompts asking for "catchy" headings push models toward sound patterns whether or not the words carry information.

The block below applies alliteration inside a larger prompt that already states the task.

```markdown
## Principle: alliteration
Write the heading so that every word names a fact from the Reference
section. Use alliteration only if the factual words allow it.
- Do not add words for sound.
- Offer one version with alliteration and one without.

## Reference: facts
[List the changes the heading should name.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "alliteration," rhetoric.byu.edu. CC BY 3.0.
- Silva notes Pontano's coinage and the modern narrowing of the term.
