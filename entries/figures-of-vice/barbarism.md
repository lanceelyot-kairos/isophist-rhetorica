---
id: barbarism
title: Barbarism
kind: term
in_set: "[[figures-of-vice]]"
names:
  greek: [barbarismos]
  latin: [barbarismus]
  english: [barbarism]
description: "Nonstandard or foreign speech, a word forced awkwardly into meter, or unconventional pronunciation."
answers_question: "What is barbarism as a fault of style?"
part_of: ["[[figures-of-vice]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[solecism]]", "[[cacozelia]]", "[[graecismus]]", "[[metaplasm]]"]
domain: stable
status: draft
sources:
  - Quintilian 1.5.5-33
  - Sherry (1550) 36
silva_url: https://rhetoric.byu.edu/Figures/B/barbarism.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [barbarism, nonstandard usage, mispronunciation, correctness, vice]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Barbarism

## What barbarism is
<!-- type: concept -->

Barbarism comes from the Greek *barbarizein*, "to act like a foreigner." Its Greek name is *barbarismos*, and its Latin name is *barbarismus*.

It names three faults: nonstandard or foreign speech (see [cacozelia](cacozelia.md)), a word awkwardly forced into a poem's meter, and unconventional pronunciation, such as "bur-goy'-zee" for "bourgeoisie." Silva's literary example is Thomas Nashe's Latin-stuffed preface to Greene's *Menaphon*.

Like [solecism](../figures-of-grammar/solecism.md), a barbarism can be made by any of the [four kinds of change](../general-strategies/general-strategies.md): adding, omitting, transposing or substituting. A fault in a single word is a barbarism. A fault in how words combine is a solecism. When the same changes are made on purpose, the tradition calls them [metaplasm](../metaplasm/metaplasm.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | bar'-bar-ism |
| Greek | barbarismos |
| Latin | barbarismus |
| English | barbarism |
| Virtue of style | Correctness, the virtue barbarism violates |
| Related | [Solecism](../figures-of-grammar/solecism.md), [cacozelia](cacozelia.md), [graecismus](graecismus.md), [metaplasm](../metaplasm/metaplasm.md) |

## When it works and when it misfires
<!-- type: principle -->

Barbarism is measured against a standard, so the judgment shifts with the audience. A regional or technical form that one audience hears as a fault is normal for another. The useful question is whether the form will distract this audience from the point.

In a team style guide this means flagging forms by what they cost with the intended readers rather than by one list of banned words. A form careful readers notice as an error deserves a different note from one that is merely stiff.

## Example: a style guide that flags nonstandard forms
<!-- type: example -->

A team style guide flags "irregardless" and "utilize" for revision. The first is a barbarism by most standards, a nonstandard form that readers will notice. The second is standard but affected, and the guide flags it for that reason instead: "use" says the same thing.

Barbarism, in its first sense, is nonstandard or foreign speech. The guide treats the two differently because their costs are different: "irregardless" costs credibility with careful readers, while "utilize" only costs a syllable and a little warmth. Writers appreciate the distinction more than a blanket ban.

## Machine rhetorics: standard forms by default
<!-- type: machine-rhetorics -->

Generated text rarely contains barbarisms in the classical sense. Models default to standard forms, which removes one class of error and can also remove a speaker's voice in dialogue and quotation. Where nonstandard forms are deliberate, the prompt has to say so.

**Claim:** Generated text rarely contains barbarisms in the classical sense.

**Grounds:** Models default to standard forms, which removes errors and can also flatten voice in dialogue.

The block below applies barbarism inside a larger prompt that already states the task.

```markdown
## Principle: barbarism
Use standard forms throughout, except in quoted speech where the
Reference section says to keep the speaker's own words.
- Flag nonstandard forms outside quotations.

## Reference: quotations
[List any quotations whose wording must be kept.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "barbarism," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 1.5.5-33; Sherry (1550) 36 (cited by Silva).
