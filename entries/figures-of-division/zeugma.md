---
id: zeugma
title: Zeugma
kind: term
in_set: "[[figures-of-division]]"
names:
  greek: [zeugma]
  latin: [adnexio, iunctio]
  english: [single supply, yoking]
description: "One word, usually the main verb, governing two or more parts of a sentence."
answers_question: "What is zeugma, and how do its varieties differ?"
part_of: ["[[figures-of-division]]", "[[figures-of-parallelism]]"]
precedes: []
follows: []
opposes: ["[[diazeugma]]", "[[hypozeuxis]]"]
prepares_for: []
employs: []
related: ["[[syllepsis]]", "[[prozeugma]]", "[[mesozeugma]]", "[[hypozeugma]]", "[[epizeugma]]", "[[diazeugma]]", "[[hypozeuxis]]", "[[parallelism]]", "[[ellipsis]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.27.37-38
  - Isidore 1.36.3
  - Sherry (1550)
silva_url: https://rhetoric.byu.edu/Figures/Z/zeugma.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [zeugma, ellipsis, governing verb, yoking]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Zeugma

## What zeugma is
<!-- type: concept -->

Zeugma comes from the Greek for "a yoking." Its Latin names are *adnexio* and *iunctio*, and in English it is single supply or yoking.

It is the general term for one part of speech, most often the main verb, governing two or more parts of a sentence. Silva's example: "As Virgil guided Dante through Inferno, the Sibyl Aeneas Avernus," where "guided" and "through" are supplied for the second pair. Zeugma figures all use [ellipsis](../figures-of-omission/ellipsis.md) and [parallelism](../figures-of-parallelism/parallelism.md).

Silva sorts them by the governing verb's position ([prozeugma](prozeugma.md), [mesozeugma](mesozeugma.md), [hypozeugma](hypozeugma.md), [epizeugma](epizeugma.md)) or by a governing noun ([diazeugma](../figures-of-repetition/diazeugma.md), [hypozeuxis](../figures-of-repetition/hypozeuxis.md)). Those two run the other way, with one subject driving several verbs, which is why this collection also records them as zeugma's opposites. Zeugma is sometimes used as a synonym for [syllepsis](syllepsis.md), which Silva treats as a narrower kind.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | zoog'-ma |
| Greek | zeugma |
| Latin | adnexio, iunctio |
| English | single supply, yoking |
| Related | [Syllepsis](syllepsis.md), [prozeugma](prozeugma.md), [mesozeugma](mesozeugma.md), [hypozeugma](hypozeugma.md), [epizeugma](epizeugma.md), [diazeugma](../figures-of-repetition/diazeugma.md), [hypozeuxis](../figures-of-repetition/hypozeuxis.md), [parallelism](../figures-of-parallelism/parallelism.md) |

## When it works and when it misfires
<!-- type: principle -->

Zeugma compresses: it lets the reader supply the repeated word, which makes the sentence quicker and ties the parts together. It fails when the reader cannot tell what to supply. It also misfires when the verb fits one clause in a different sense than another, unless that shift is the point, as in [syllepsis](syllepsis.md).

In workplace writing zeugma suits changelogs, status lines and summaries, where several items share one action. Write the full sentences elsewhere and keep the compressed line as the summary.

## Example: one verb, two clauses
<!-- type: example -->

A software company's version history reads: "Version 3 adds offline mode; version 4, shared folders; version 5, the API." The verb "adds" governs every clause.

Zeugma compresses the history into one line a reader takes in at a glance, and the pattern makes it easy to see what each version contributed. The figure works because the clauses are parallel and the verb is the same. If version 5 had removed something, the pattern would break, and so would the reader's expectation.

The release notes page uses full sentences for each version below. The zeugma is the summary at the top.

## Machine rhetorics: compression in revision
<!-- type: machine-rhetorics -->

Models seldom produce zeugma unprompted, because repeating the verb is the safer, more common pattern. Zeugma is a revision move a human writer adds to tighten generated prose, especially in summaries and changelogs.

**Claim:** Models seldom produce zeugma unprompted, because repeating the verb is the safer, more common pattern.

**Grounds:** Zeugma is a revision move a human writer adds to tighten generated prose.

The block below applies zeugma inside a larger prompt that already states the task.

```markdown
## Principle: zeugma
Compress the parallel clauses in the Reference section so one verb
governs them all.
- State the verb once.
- Check that the verb applies to every clause in the same sense.

## Reference: clauses
[Paste the parallel clauses to compress.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "zeugma," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.27.37-38 ("disiunctio," "coniunctio," "adiunctio"); Isidore 1.36.3; Sherry (1550) (cited by Silva).
