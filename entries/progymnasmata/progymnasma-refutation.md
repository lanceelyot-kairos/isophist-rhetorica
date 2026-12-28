---
id: progymnasma-refutation
title: Refutation
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [anaskeue]
  latin: [refutatio]
  english: [refutation]
description: The fifth progymnasma, in which a student argues that a story or claim is false or improbable, testing it against a fixed list of criteria.
answers_question: How did students refute a narrative, and what criteria did they test it against?
position: 5
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-confirmation]]"]
follows: ["[[progymnasma-proverb]]"]
opposes: ["[[progymnasma-confirmation]]"]
prepares_for: ["[[progymnasma-thesis]]", "[[refutatio]]"]
employs: []
related: ["[[progymnasma-narrative]]", "[[in-utramque-partem]]"]
domain: stable
status: draft
sources:
  - Quintilian, Institutio Oratoria 2.4.18-19
  - Aphthonius, Progymnasmata, on refutation
  - Hermogenes (attributed), Progymnasmata, on refutation
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Refutation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [refutation, anaskeue, criteria, credibility]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Refutation

## What the refutation exercise is
<!-- type: concept -->

Refutation is *anaskeue* in Greek and *refutatio* in Priscian's Latin.

It asks the student to overturn a story or claim that others accept. The classic targets were myths and legends, such as the story of Daphne turning into a laurel to escape Apollo. The student did not simply deny the story. They tested it, point by point, against criteria for what a believable account must be.

Refutation and [confirmation](progymnasma-confirmation.md) are paired. Together they rehearse the two halves of the argument that a speaker later combines in the [thesis](progymnasma-thesis.md) and in a full speech.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | anaskeue |
| Latin | refutatio (Priscian) |
| Set and position | [Progymnasmata](progymnasmata.md), 5 of 14 |
| Previous and next | [Proverb](progymnasma-proverb.md), [confirmation](progymnasma-confirmation.md) |
| Paired with | [Confirmation](progymnasma-confirmation.md), which uses the opposite criteria |
| Criteria (Aphthonius) | obscure, incredible, impossible, illogical, unfitting, unprofitable |

From Hermogenes onward, refutation comes before confirmation in the sequence.

## How to refute a story
<!-- type: task -->

1. Discredit the people who tell or believe the story.
2. Summarize the story fairly.
3. Show that it is unclear.
4. Show that it is not credible.
5. Show that it is impossible.
6. Show that it does not hang together logically.
7. Show that it is unfitting, out of keeping with the people or gods involved.
8. Show that it serves no good purpose.

## When it works and when it misfires
<!-- type: principle -->

Refutation works when the summary in step two is fair. A refutation of a straw version persuades only readers who already agreed.

The first step deserves caution in modern use. Discrediting the teller was standard in the handbooks, but in professional writing an attack on the source reads as evasion unless the source's reliability is the actual question. Use the content criteria first.

## Example: a vendor case study
<!-- type: example -->

Claim to refute: a vendor case study says a team "cut documentation time by 80 percent" after adopting an AI writing tool.

The case study is unclear about what counted as documentation time (obscure). An 80 percent cut with no change in review steps is hard to believe (incredible). The figure would require reviewers to read five times faster (near impossible).

The study measured drafting time but reports a saving on the whole cycle (illogical). A vendor-written study is a poor fit for a neutral claim (unfitting). And adopting a process on the strength of one unverified figure helps no one (unprofitable).

## Machine rhetorics: a rubric for checking output
<!-- type: machine-rhetorics -->

A writer asks a model to summarize a vendor report and gets a confident summary of an 80 percent time saving. Run through the refutation exercise's six criteria, the summary shows its weak points: the report is unclear about what was measured, and the saving is not possible given the team sizes it describes. The criteria work as a checklist for any generated claim.

**Claim:** The six criteria make a usable checklist for reviewing AI-generated text, which often fails on credibility and internal logic while reading smoothly.

**Grounds:** Fluent output can hide claims that do not follow from each other or figures with no source. Smoothness is not one of the six criteria. The criteria ask about the content.

The block below applies refutation inside a larger prompt that already states the task.

```markdown
## Principle: refutation
Test the claim in the Reference section against the six criteria:
unclear, incredible, impossible, illogical, inconsistent and
unfitting.
- Give one sentence of evidence for each criterion that applies.
- Say which criterion most weakens the claim.

## Reference: claim
[Paste the claim or report to test.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: refutation," rhetoric.byu.edu. CC BY 3.0.
- Quintilian, *Institutio Oratoria* 2.4.18-19 (cited by Silva).
- Aphthonius and Hermogenes, *Progymnasmata*, on refutation. Translation in Kennedy, *Progymnasmata* (2003).
