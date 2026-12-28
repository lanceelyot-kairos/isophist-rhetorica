---
id: symperasma
title: Symperasma
kind: term
in_set: "[[figures-of-summary]]"
names:
  greek: [symperasma, athroesmus]
  latin: []
  english: [concluding summary]
description: "A conclusion that includes a brief summary of what came before."
answers_question: "What is symperasma?"
part_of: ["[[figures-of-summary]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[anacephalaeosis]]", "[[epiphonema]]"]
domain: stable
status: draft
sources:
  - Bullinger, Figures of Speech Used in the Bible
silva_url: https://rhetoric.byu.edu/Figures/S/symperasma.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [symperasma, conclusion, summary]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Symperasma

## What symperasma is
<!-- type: concept -->

Symperasma comes from the Greek for "a finishing or end." It is also called athroesmus, and in English a concluding summary.

It is a conclusion that includes a brief summary of what came before. Where [anacephalaeosis](anacephalaeosis.md) names the recap itself, symperasma names the conclusion that carries one. Silva draws its example from the genealogy in Matthew, which ends by counting the generations it has listed.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | sym-per-as'-ma |
| Greek | symperasma, athroesmus |
| Latin | None recorded |
| English | concluding summary |
| Related | [Anacephalaeosis](anacephalaeosis.md), [epiphonema](epiphonema.md) |

## When it works and when it misfires
<!-- type: principle -->

A concluding summary is most useful when it adds a count, a total or a pattern the reader could not see while reading item by item. It misfires when it only repeats the last few items, or when the total is wrong, since a reader who checks one number and finds it off stops trusting the rest.

In release notes or a project close-out, end with the total and the one or two items that matter most. Check every number against its source before the document goes out.

## Example: a conclusion that gives the list a shape
<!-- type: example -->

A long changelog for a quarterly release ends: "In all, this release closes 42 issues, 9 of them reported by customers, and removes the last dependency on the old authentication service." The summary gives the list a shape.

Symperasma is a conclusion that carries a brief summary. Readers who skimmed the forty-two items get the scale and the two facts that matter most: customer-reported fixes and the end of an old dependency. The release manager checked the count against the issue tracker before publishing.

## Machine rhetorics: totals worth checking
<!-- type: machine-rhetorics -->

Concluding counts in generated summaries need checking, because models can miscount items they have just listed. A total is a factual claim, and the source list is right there to count.

**Claim:** Concluding counts in generated summaries need checking, because models can miscount items they have just listed.

**Grounds:** A total is a factual claim that is easy to verify against the list.

The block below applies symperasma inside a larger prompt that already states the task.

```markdown
## Principle: symperasma
End with a one-sentence conclusion that gives the total and the most
important items from the Reference section.
- Use the count from the Reference section, not your own.
- Name the one or two items that matter most.

## Reference: list and count
[Paste the list and its verified count.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "symperasma," rhetoric.byu.edu. CC BY 3.0.
- Bullinger (cited by Silva, no page given).
