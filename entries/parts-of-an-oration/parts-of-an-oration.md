---
id: parts-of-an-oration
title: Parts of an oration
kind: set
names:
  greek: []
  latin: [partes orationis]
  english: [parts of an oration, parts of a speech]
description: "The six parts of a classical oration, from introduction to conclusion."
answers_question: "What are the six parts of a classical oration, and which appeal belongs to each?"
part_of: ["[[arrangement]]"]
members: ["[[exordium]]", "[[narratio]]", "[[partitio]]", "[[confirmatio]]", "[[refutatio]]", "[[peroratio]]"]
ordered: true
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.13-19
  - Cicero, De Inventione 1.19-56
  - Quintilian 4-6
silva_url: https://rhetoric.byu.edu/Canons/Arrangement.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [arrangement, oration, structure, exordium, peroratio]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Parts of an oration

## What the parts of an oration are
<!-- type: concept -->

The parts of an oration, in Latin *partes orationis*, are also called the parts of a speech.

The classical oration had six parts, the core of the canon of [arrangement](../canons-of-rhetoric/arrangement.md). Each had its job, and Cicero matched [appeals](../persuasive-appeals/persuasive-appeals.md) to them: establish credibility in the introduction, argue through the middle, move the audience at the end.

## The terms in this set
<!-- type: reference; part: members -->

| Part | Greek | Job | Main appeal |
|---|---|---|---|
| 1. [Exordium](exordium.md) | prooimion | Introduce the subject and win goodwill | Ethos |
| 2. [Narratio](narratio.md) | diegesis | State the facts | Logos |
| 3. [Partitio](partitio.md) | | Outline what follows | Logos |
| 4. [Confirmatio](confirmatio.md) | pistis | Prove the case | Logos |
| 5. [Refutatio](refutatio.md) | | Answer the opposition | Logos |
| 6. [Peroratio](peroratio.md) | epilogos | Sum up and move the audience | Pathos |

## Using the set today
<!-- type: principle -->

The order works because each part answers the question a listener has at that point: what is this, what happened, what will you argue, why should I believe it, what about the other side, and what now. It misfires when it is followed by rote, so a short message carries six parts it does not need.

Many professional genres still follow this order: a proposal's background, scope, justification, risks and call to action map closely onto it. The order is a default, not a rule, and documents for busy readers often move the conclusion to the top.

## Example: a proposal in six parts
<!-- type: example -->

A proposal for a new documentation platform follows the classical parts. The [exordium](exordium.md) states the purpose and the writer's credibility in two sentences. The [narratio](narratio.md) describes the current process and its cost. The [partitio](partitio.md) lists three findings.

The [confirmatio](confirmatio.md) gives the evidence. The [refutatio](refutatio.md) answers the cost and disruption objections. The [peroratio](peroratio.md) names the decision and its deadline.

The parts give a persuasive document its skeleton. Each has its own job, and a proposal that skips one leaves a question unanswered.

## Machine rhetorics: a skeleton for generation
<!-- type: machine-rhetorics -->

A model asked for a proposal in one pass tends to overbuild the background, skip the refutation and end with a restating summary. Generating the proposal part by part, with each part's job named, produces a draft the writer can check section by section.

**Claim:** The six parts make a reliable skeleton for generating persuasive documents section by section.

**Grounds:** Asking a model for each part separately, with its job stated, avoids the drift and repetition common in single-pass long drafts.

Each member page carries a prompt block that applies its term inside a larger prompt.

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "arrangement," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 3.13-19; Cicero, *De Inventione* 1.19-56; Quintilian, books 4-6 (cited by Silva across the part pages).
