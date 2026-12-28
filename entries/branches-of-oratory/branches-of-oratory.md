---
id: branches-of-oratory
title: Branches of oratory
kind: set
names:
  greek: []
  latin: [genera causarum]
  english: [branches of oratory, kinds of causes]
description: "The three classical kinds of oratory, judicial, deliberative and epideictic, each tied to a time, a purpose and special topics."
answers_question: "What are the three branches of oratory, and how does each relate to time and purpose?"
part_of: []
members: ["[[judicial]]", "[[deliberative]]", "[[epideictic]]"]
ordered: false
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 1.3
  - Cicero, Topica 23.91
  - Quintilian 3.4
silva_url: https://rhetoric.byu.edu/Branches%20of%20Oratory/Branches%20of%20Oratory.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [judicial, deliberative, epideictic, genres, purpose]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Branches of oratory

## What the branches of oratory are
<!-- type: concept -->

The branches of oratory are the three kinds of causes that classical rhetoric recognized. Latin writers called them the *genera causarum*.

Aristotle tied each branch to a time, a purpose and its own [special topics of invention](../topics-of-invention/topics-of-invention.md). Students learned to recognize the right branch both to analyze speeches and to compose them. The three do not cover every kind of discourse. Quintilian listed many other divisions.

The branches persist because they map onto common social situations where persuasion matters.

## The terms in this set
<!-- type: reference; part: members -->

| Branch | Time | Purpose | Special topics |
|---|---|---|---|
| [Judicial oratory](judicial.md) | Past | Accuse or defend | [Justice and injustice](../topics-of-invention/special-topics-judicial.md) |
| [Deliberative oratory](deliberative.md) | Future | Urge or dissuade | [The good and the unworthy, the advantageous and the disadvantageous](../topics-of-invention/special-topics-deliberative.md) |
| [Epideictic oratory](epideictic.md) | Present | Praise or blame | [Virtue and vice](../topics-of-invention/special-topics-epideictic.md) |

## Using the set today
<!-- type: principle -->

Naming the branch clarifies what a text must do. Many professional genres map cleanly. Incident reviews lean judicial, proposals deliberative and award citations epideictic. Texts that mix branches without noticing often confuse their readers.

## Example: one failed release, three documents
<!-- type: example -->

A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. The same event calls for three documents, one per branch, and each branch page works through its own:

| Branch | Document | Its question |
|---|---|---|
| [Judicial](judicial.md) | The incident review | Did the release meet the checklist? |
| [Deliberative](deliberative.md) | The proposal to the director | Should we add an automated test? |
| [Epideictic](epideictic.md) | The recognition note | What did Priya do that we want to keep? |

The trouble starts when the branches blur. Suppose the incident review ends with "Thanks to Priya for the quick fix, and we should probably automate this." Each half belongs to another document. The thanks sits awkwardly next to a finding of process failure, and the recommendation arrives without the cost comparison a decision needs. Splitting the three lets each one do its own job.

## Machine rhetorics: naming the branch in a prompt
<!-- type: machine-rhetorics -->

Ask a model to "write up the November 3 release problem" and it has to guess the branch. A common result mixes all three: a timeline, a few recommendations and a closing thank-you, none of them developed.

**Claim:** A prompt that names the branch, states what to measure against and says what to leave out gets a draft that stays inside one branch.

**Qualifier:** This is a pattern from practice, not a tested result. Check the draft against the exclusions.

Each branch page has a prompt block for its branch, in the information-typed structure used across this collection. The blocks differ in these lines:

| Branch | Time and question | Measure against | Leave out |
|---|---|---|---|
| [Judicial](judicial.md) | Past: did it meet the standard? | A rule, policy or agreement, and the record | Recommendations, praise and blame |
| [Deliberative](deliberative.md) | Future: what should we do? | Costs, risks and gains of each option | Fault-finding about the past |
| [Epideictic](epideictic.md) | Present: what do we value here? | Specific deeds and a shared value | Policy proposals and verdicts |

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "branches of oratory," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 1.3; Cicero, *Topica* 23.91; Quintilian 3.4 (cited by Silva).
