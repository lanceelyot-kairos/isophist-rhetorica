---
id: synchysis
title: Synchysis
kind: term
in_set: "[[figures-of-order]]"
names:
  greek: [synchysis]
  latin: [confusio]
  english: [confusion]
description: "Arranging words so confusedly that the sentence is hard to follow; hyperbaton taken to an extreme."
answers_question: "What is synchysis?"
part_of: ["[[figures-of-order]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[hyperbaton]]", "[[anastrophe]]", "[[cacosyntheton]]"]
domain: stable
status: draft
sources:
  - Bede 614-15
  - Peacham (1577) G1r
silva_url: https://rhetoric.byu.edu/Figures/S/synchysis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [synchysis, confusion, word order, vice]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Synchysis

## What synchysis is
<!-- type: concept -->

Synchysis comes from the Greek for "mingling" or "confusing." Its Latin name is *confusio*, and in English it is confusion.

It is a confused arrangement of words, [hyperbaton](hyperbaton.md) or [anastrophe](anastrophe.md) taken so far that it obscures the sense. It can be accidental or deliberate. Latin poetry uses it on purpose, interleaving words that agree by inflection. English, which depends on word order, cannot follow it far.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | sin'-ki-sis |
| Greek | synchysis |
| Latin | confusio |
| English | confusion |
| Related | [Hyperbaton](hyperbaton.md), [anastrophe](anastrophe.md), [cacosyntheton](cacosyntheton.md) |

## When it works and when it misfires
<!-- type: principle -->

In English, synchysis is almost always a fault. A sentence whose words must be sorted before they can be read has failed its reader. In Latin verse the reader could sort words by their endings, so the tangle could please. English gives the reader no such help, so the same tangle only slows the reading.

In workplace writing synchysis usually comes from stacked qualifications in memos, policies and contracts. Split the sentence and put the subject and verb near the start.

## Example: a sentence too tangled to read
<!-- type: example -->

A board memo contains this sentence: "Approved by the committee, which met Tuesday, the budget, revised, goes to the board." The words are all there, but the order is so mixed that readers have to reconstruct the sentence.

Synchysis is a confused arrangement of words. In Latin poetry it could be deliberate. In a memo it is a fault.

The fix is to split and reorder: "The committee approved the revised budget on Tuesday. It now goes to the board." Two short sentences in normal order carry the same information with no rereading.

## Machine rhetorics: long sentences
<!-- type: machine-rhetorics -->

Synchysis shows up in generated legal and policy text that stacks qualifying phrases. Splitting such sentences is the fix, and a model can do it reliably when asked.

**Claim:** Synchysis shows up in generated legal and policy text that stacks qualifying phrases.

**Grounds:** Splitting such sentences is the fix, and a model can do it reliably when asked.

The block below applies synchysis inside a larger prompt that already states the task.

```markdown
## Principle: synchysis
Rewrite any sentence in the draft that a reader would need to reread,
using normal word order and shorter sentences.
- Put the subject and verb near the start.
- Split sentences with more than one qualifying phrase.

## Reference: draft
[Paste the draft.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "synchysis," rhetoric.byu.edu. CC BY 3.0.
- Bede 614-15; Peacham (1577) G1r (cited by Silva).
