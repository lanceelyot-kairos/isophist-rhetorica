---
id: deliberative
title: Deliberative oratory
kind: term
in_set: "[[branches-of-oratory]]"
names:
  greek: []
  latin: []
  english: [deliberative oratory, legislative oratory]
description: "The branch of oratory concerned with future action, aimed at urging or dissuading."
answers_question: "What is deliberative oratory, and what topics does it rely on?"
part_of: ["[[branches-of-oratory]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[judicial]]", "[[epideictic]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 1.4-8
  - Cicero, De Inventione 2.52-58
silva_url: https://rhetoric.byu.edu/Branches%20of%20Oratory/Deliberative.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [deliberative, policy, proposal, future, advantage]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Deliberative oratory

## What deliberative oratory is
<!-- type: concept -->

Deliberative oratory, sometimes called legislative, began in political assemblies. It concerns policy and the future: whether a course of action will help or harm. Aristotle gave it four special topics in two pairs, the good and the unworthy, and the advantageous and the disadvantageous. It has come to cover any argument for or against a future action. Its school exercise was the *suasoria*. (Silva Rhetoricae, "deliberative oratory.")

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | None recorded |
| English | deliberative oratory, legislative oratory |
| Related | [Judicial oratory](judicial.md), [epideictic oratory](epideictic.md) |

## When it works and when it misfires
<!-- type: principle -->

Deliberative writing persuades by weighing consequences. It is strongest when it states the options fairly and shows the tradeoffs, and weakest when it pretends there is only one choice.

## Example: the proposal after a failed release
<!-- type: example -->

A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. A week later the team lead writes to the director about what to do next. That proposal is the deliberative document. It looks forward and weighs options by their consequences.

The lead sets out two options. The first keeps the manual clean-machine check and enforces it with a sign-off field the release tool won't skip. The second adds an automated test that runs every install guide against the current build. "The test costs about two days of engineering time to set up and a few minutes per release after that. The November 3 weekend cost support roughly three days. The manual check failed once under deadline pressure and would face the same pressure again. I recommend the automated test, with a decision by December 15 so it is in place for the January release."

The past appears only as evidence for a consequence. The proposal does not reopen who skipped the check; the incident review settled what happened, and this document builds on it.

## Machine rhetorics: balanced to a fault
<!-- type: machine-rhetorics -->

Ask a model "Should we automate testing of our install guides?" and a common answer lists benefits, lists drawbacks and closes with "The right choice depends on your team's priorities and resources." Every line is reasonable, and the reader still has to do the deliberating.

**Claim:** Generated recommendations often hedge into "it depends," avoiding the commitment that deliberative writing requires.

**Grounds:** Assistant-style answers tend to present balanced considerations without a decision, especially when the prompt gives no costs to weigh.

**Qualifier:** A prompt that supplies the options' costs and asks for one recommendation usually gets one; check that the reason given is the strongest one.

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
