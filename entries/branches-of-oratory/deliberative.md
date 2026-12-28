---
id: deliberative
title: Deliberative oratory
kind: term
in_set: "[[branches-of-oratory]]"
names:
  greek: [symbouleutikos]
  latin: [genus deliberativum]
  english: [deliberative oratory, legislative oratory]
description: "The branch of oratory concerned with future action, aimed at urging or dissuading."
answers_question: "What is deliberative oratory, and what topics does it rely on?"
part_of: ["[[branches-of-oratory]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[judicial]]", "[[epideictic]]", "[[special-topics-deliberative]]", "[[declamation]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 1.4-8
  - Cicero, De Inventione 2.52-58
  - Aristotle, Rhetoric 1.3; Rhetorica ad Herennium 1.2; Cicero, De Inventione 1.7
silva_url: https://rhetoric.byu.edu/Branches%20of%20Oratory/Deliberative.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [deliberative, policy, proposal, future, advantage]
date_drafted: 2026-12-16
review_status: reviewed
reviewed_on: 2026-12-22
---

# Deliberative oratory

## What deliberative oratory is
<!-- type: concept -->

Deliberative oratory, sometimes called legislative, began in political assemblies. Aristotle called it *symbouleutikos*, the oratory of counsel, and Latin writers called it *genus deliberativum*.

It concerns policy and the future: whether a course of action will help or harm. Its school exercise was the *suasoria*, a practice speech advising a historical figure facing a decision (see [declamation](../rhetorical-pedagogy/declamation.md)).

Aristotle named five subjects that assemblies deliberate about most (*Rhetoric* 1.4). They still map onto ordinary organizational decisions.

| Aristotle's subject | What it covered | Workplace equivalent |
|---|---|---|
| Ways and means | Revenue and public spending | Budgets, headcount, pricing |
| War and peace | When to fight, when to make terms | Competition, partnerships, mergers |
| National defense | Guarding territory and its forts | Security, risk, continuity planning |
| Imports and exports | Food supply and trade | Vendors, supply chains, sourcing |
| Legislation | Which laws to pass | Policies, standards, style guides |

Behind all five sits one end, the happiness of the community, which Aristotle breaks into the goods a choice can secure or lose (1.5-6). He gave the branch four [special topics](../topics-of-invention/special-topics-deliberative.md) in two pairs. Each pair asks a different question of the same option.

| Pair | Topic | Question it asks |
|---|---|---|
| Worth | The good | Is this the right thing to do? |
| Worth | The unworthy | Would doing this shame us? |
| Interest | The advantageous | Will this serve us? |
| Interest | The disadvantageous | Will this cost or harm us? |

The branch now covers any argument for or against a future action.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | symbouleutikos |
| Latin | genus deliberativum |
| English | deliberative oratory, legislative oratory |
| Related | [Judicial oratory](judicial.md), [epideictic oratory](epideictic.md), [special topics of deliberative oratory](../topics-of-invention/special-topics-deliberative.md), [declamation](../rhetorical-pedagogy/declamation.md) |

## When it works and when it misfires
<!-- type: principle -->

Deliberative writing persuades by weighing consequences. It is strongest when it states the options fairly and shows the tradeoffs, and weakest when it pretends there is only one choice.

## Example: the proposal after a failed release
<!-- type: example -->

A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. A week later the team lead writes to the director about what to do next. That proposal is the deliberative document. It looks forward and weighs options by their consequences.

The lead sets out two options. The first keeps the manual clean-machine check and enforces it with a sign-off field the release tool won't skip. The second adds an automated test that runs every install guide against the current build. "The test costs about two days of engineering time to set up and a few minutes per release after that. The release weekend cost support roughly three days. The manual check failed once under deadline pressure and would face the same pressure again. I recommend the automated test, with a decision by December 15 so it is in place for the January release."

The past appears only as evidence for a consequence. The proposal does not reopen who skipped the check. The incident review settled what happened, and this document builds on it.

## Machine rhetorics: balanced to a fault
<!-- type: machine-rhetorics -->

Ask a model "Should we automate testing of our install guides?" and a common answer lists benefits, lists drawbacks and closes with "The right choice depends on your team's priorities and resources." Every line is reasonable, and the reader still has to do the deliberating.

**Claim:** Generated recommendations often hedge into "it depends," avoiding the commitment that deliberative writing requires.

**Grounds:** Assistant-style answers tend to present balanced considerations without a decision, especially when the prompt gives no costs to weigh.

**Qualifier:** A prompt that supplies the options' costs and asks for one recommendation usually gets one. Check that the reason given is the strongest one.

The prompt block below applies the branch. Drop it into a larger prompt that already states the task.

```markdown
## Principle: branch of oratory
This document is deliberative. It looks forward and asks what we
should do.
- Compare the options in the Reference section by cost, risk and gain.
- End with one recommendation, the single strongest reason for it
  and a decision date.
- Mention the past only as evidence for a consequence. Leave out
  fault-finding.

## Reference: the options
[List each option with what you know about its cost, risk and payoff.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "deliberative oratory," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 1.4-8; Cicero, *De Inventione* 2.52-58 (cited by Silva).
- Aristotle, *Rhetoric* 1.3 (*symbouleutikos*); *Rhetorica ad Herennium* 1.2 and Cicero, *De Inventione* 1.7 (*genus deliberativum*).
