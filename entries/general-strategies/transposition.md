---
id: transposition
title: Transposition
kind: term
in_set: "[[general-strategies]]"
names:
  greek: []
  latin: [transmutatio, transferendo]
  english: [transposition, reordering]
description: "The category of change that alters the normal order of letters, words or events."
answers_question: "What figures and strategies work by transposition?"
part_of: ["[[general-strategies]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[figures-of-order]]", "[[hyperbaton]]", "[[addition]]", "[[subtraction]]", "[[substitution]]"]
domain: stable
status: draft
sources:
  - Quintilian 1.5.38
silva_url: https://rhetoric.byu.edu/Four_Changes/Transposition.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [transposition, transmutatio, order, hyperbaton, four categories of change]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Transposition

## What transposition is
<!-- type: concept -->

Transposition, in Latin *transmutatio* or *transferendo*, is also called reordering.

It is one of the four [general rhetorical strategies](general-strategies.md): changing the normal order or arrangement. It works at several levels.

Letters within a word are transposed in [metathesis](../figures-of-order/metathesis.md). The grammatical order of words is transposed in [hyperbaton](../figures-of-order/hyperbaton.md), which names the whole family of such figures. The time order of events is transposed in [hysteron proteron](../figures-of-order/hysteron-proteron.md). Rhetorical [imitation](../rhetorical-pedagogy/imitation.md) also used transposition as a method, rearranging a model to make something new.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | transmutatio, transferendo |
| English | transposition, reordering |
| Letters | [Metathesis](../figures-of-order/metathesis.md) |
| Words (the hyperbaton family) | [Anastrophe](../figures-of-order/anastrophe.md), [tmesis](../figures-of-interruption/tmesis.md), [hysterologia](../figures-of-interruption/hysterologia.md), [hypallage](../figures-of-order/hypallage.md), [parenthesis](../figures-of-interruption/parenthesis.md), [epergesis](../figures-of-amplification/epergesis.md) |
| Events | [Hysteron proteron](../figures-of-order/hysteron-proteron.md) |
| See also | [Figures of order](../figures-of-order/figures-of-order.md) |
| Related | [Figures of order](../figures-of-order/figures-of-order.md), [hyperbaton](../figures-of-order/hyperbaton.md), [addition](addition.md), [subtraction](subtraction.md), [substitution](substitution.md) |

## When it works and when it misfires
<!-- type: principle -->

Order carries emphasis: the beginning and end of a sentence are the strong positions. Transposition moves the important element into one of them. It fails when the reader can no longer follow the syntax, or when every sentence is turned around for emphasis, so nothing stands out.

In warnings and instructions, put the action first and the consequence last, where it carries stress. In a report, move the finding to the start of the paragraph instead of leaving it after the background.

## Example: moving the consequence to the end
<!-- type: example -->

A setup guide warns: "Data loss can occur if you skip this step." The editor transposes: "Skip this step and you can lose data." The consequence moves to the end, where it lands.

Transposition changes order. In English, the end of a sentence carries stress, so moving the consequence there makes the warning harder to skim past. The revision also starts with the action, "skip this step," which is the thing the reader is tempted to do. Fewer users skip the step in the next release.

## Machine rhetorics: asking for reorders
<!-- type: machine-rhetorics -->

Transposition is the revision models handle least predictably when it is requested vaguely. "Make this stronger" may reorder, rephrase or add. Asking specifically to "move the consequence to the end of the sentence" gets a reliable result.

**Claim:** Transposition is the revision models handle least predictably when it is requested vaguely.

**Grounds:** Vague requests for stronger phrasing may reorder, rephrase or add, inconsistently.

The block below applies transposition inside a larger prompt that already states the task.

```markdown
## Principle: transposition
Reorder each warning in the draft so the action comes first and the
consequence comes last.
- Do not change the words otherwise.

## Reference: warnings
[Paste the warnings.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Transposition," rhetoric.byu.edu. CC BY 3.0.
