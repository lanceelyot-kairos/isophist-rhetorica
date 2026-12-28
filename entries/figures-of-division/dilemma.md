---
id: dilemma
title: Dilemma
kind: term
in_set: "[[figures-of-division]]"
names:
  greek: [dilemma]
  latin: []
  english: [double proposition]
description: "Offering an opponent a choice between two alternatives that are both unfavorable."
answers_question: "What is a rhetorical dilemma, and how is it answered?"
part_of: ["[[figures-of-division]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[dialysis]]", "[[expeditio]]", "[[contrarium]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) T2r
silva_url: https://rhetoric.byu.edu/Figures/D/dilemma.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [dilemma, false dilemma, choice, argument]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Dilemma

## What dilemma is
<!-- type: concept -->

Dilemma comes from the Greek for "double proposition," and that phrase is also its English name.

It offers an opponent a choice between two alternatives that are both unfavorable: "Either your client is guilty of perjury, or of murder." Either answer concedes something.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | di-lem'-ma |
| Greek | dilemma |
| Latin | None recorded |
| English | double proposition |
| Topic of invention | Division, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Dialysis](dialysis.md), [expeditio](../figures-of-refutation/expeditio.md), [contrarium](../figures-of-reasoning/contrarium.md) |

## When it works and when it misfires
<!-- type: principle -->

A dilemma works because either answer concedes something, so the opponent loses ground whichever way they turn. It is answered by finding a third option ("going between the horns") or by showing that one horn is not as bad as claimed. It misfires when the reader spots the third option first, and then the whole argument looks like a trap.

In professional writing, a dilemma posed to a reader is fair only if the options really are the only two. A decision memo that offers two options should say why no third one exists.

## Example: an honest dilemma and a false one
<!-- type: example -->

A product lead writes to the director: "We can delay the launch by a month, or ship on time without the accessibility fixes." Both options are unfavorable, so the memo is a dilemma.

The director replies with one question: is there a third option? There is. The team can launch on time to existing customers, who use the current interface, and hold the public launch until the fixes are done.

The memo was honest about the two options the lead had considered. It was false as a description of the choices available. A dilemma is a strong argument when the alternatives truly are exhaustive, and a manipulative one when they are not.

## Machine rhetorics: two options by default
<!-- type: machine-rhetorics -->

Generated summaries of decisions often frame them as two options. Two is a common default, so asking "what is the third option?" is a cheap way to test a generated dilemma before anyone acts on it.

**Claim:** Generated summaries of decisions often frame them as two options.

**Grounds:** Two is a common default, so asking "what is the third option?" is a cheap way to test a generated dilemma.

The block below applies dilemma inside a larger prompt that already states the task.

```markdown
## Principle: dilemma
Present the decision in the Reference section as a dilemma only if the
two options are truly the only ones.
- State both options and the cost of each.
- List any other option the facts allow.
- If other options exist, do not frame the choice as a dilemma.

## Reference: decision
[Describe the decision and the constraints.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "dilemma," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) T2r (cited by Silva).
