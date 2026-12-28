---
id: meiosis
title: Meiosis
kind: term
in_set: "[[figures-of-definition]]"
names:
  greek: [meiosis, tapinosis]
  latin: [extenuatio, detractio, diminutio]
  english: [the disabler, belittling]
description: "Calling something by a name disproportionately smaller than it deserves."
answers_question: "What is meiosis, and how does understatement persuade?"
part_of: ["[[figures-of-definition]]"]
precedes: []
follows: []
opposes: ["[[auxesis]]"]
prepares_for: []
employs: []
related: ["[[litotes]]", "[[irony]]", "[[auxesis]]"]
domain: stable
status: draft
sources:
  - Cicero, De Oratore 3.53.202 (extenuatio)
  - Quintilian 8.3.50
  - Aquila Romanus 46
  - Melanchthon, Elementorum Rhetorices D4v
  - Sherry (1550) 61
  - Peacham (1577) N4v
  - Puttenham (1589) 195, 227
silva_url: https://rhetoric.byu.edu/Figures/M/meiosis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [meiosis, understatement, belittling, tapinosis]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Meiosis

## What meiosis is
<!-- type: concept -->

Meiosis comes from the Greek for "to make smaller." It is also called [tapinosis](tapinosis.md). Its Latin names are *extenuatio*, *detractio* and *diminutio*, and its English names are "the disabler" and belittling.

It refers to something by a name disproportionately smaller than its nature: "It's just a flesh wound," said of a lost leg. Silva calls it a kind of [litotes](../figures-of-refutation/litotes.md) and treats it as equivalent to tapinosis. Its opposite is [auxesis](../figures-of-amplification/auxesis.md) in the sense of inflated naming.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | mei-o'-sis |
| Greek | meiosis, tapinosis |
| Latin | extenuatio, detractio, diminutio |
| English | the disabler, belittling |
| Related | [Litotes](../figures-of-refutation/litotes.md), [irony](../figures-of-semantic-inversion/irony.md), [auxesis](../figures-of-amplification/auxesis.md) |

> [!note] For Lance
> Silva says meiosis and tapinosis are equivalent, so tapinosis has a stub pointing here.

## When it works and when it misfires
<!-- type: principle -->

Understatement can persuade by showing restraint, which reads as confidence, or it can belittle an opponent's point by naming it small. It misfires when the reader takes the small name at face value and misses how serious the thing is. It also misfires the other way, when readers already know the real size and take the small name as a sign that the writer is hiding something.

In professional writing meiosis is safest in low-stakes talk among peers. In anything that reports harm to customers or users, such as an incident report or an apology, give the facts at their real size first and let readers judge them.

## Example: the hiccup that cost trust
<!-- type: example -->

A payment company's status email opens: "We had a small hiccup with the payment service on Tuesday." The hiccup was four hours in which card payments failed for 18,000 merchants during the lunch rush.

Merchants who lost a day's sales read "small hiccup" as a sign that the company did not understand what had happened to them. The meiosis cost more trust than the outage. The follow-up email, written the next day, names the event at its true size: "On Tuesday, card payments failed for four hours, from 11:20 a.m. to 3:25 p.m. If you lost sales, here is how to claim a credit." Meiosis can be charming in speech among peers. In an incident report it reads as minimizing.

## Machine rhetorics: minimizing language
<!-- type: machine-rhetorics -->

Asked for a customer update about an outage, a model often reaches for softening terms: "a minor issue," "a brief disruption," "some users may have experienced." These are meiosis by default. Asking the model to state duration, scope and impact in numbers before any characterization keeps the description at its true size.

**Claim:** Generated status updates and apologies often minimize.

**Grounds:** Softening language is common in corporate communication. Meiosis in an incident report should be checked against the facts it describes.

The block below applies meiosis inside a larger prompt that already states the task.

```markdown
## Principle: meiosis
Describe the event at its true size, using the numbers in the
Reference section.
- State duration, scope and impact before any characterization.
- Do not use minimizing words such as "small," "minor," "brief" or
  "hiccup" unless the numbers support them.

## Reference: facts
[Give the duration, number affected and impact.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "meiosis," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Oratore* 3.53.202 ("extenuatio"); Quintilian 8.3.50; Aquila Romanus 46; Melanchthon, *Elementorum Rhetorices* D4v ("meiosis," "tapinosis," "diminutio"); Sherry (1550) 61; Peacham (1577) N4v; Puttenham (1589) 195, 227 (cited by Silva).
