---
id: sorites
title: Sorites
kind: term
in_set: "[[figures-of-reasoning]]"
names:
  greek: [sorites]
  latin: []
  english: [chain argument, heap]
description: "A chain of enthymemes, each claim becoming the reason for the next."
answers_question: "What is sorites, and when does a chain of reasoning become a fallacy?"
part_of: ["[[figures-of-reasoning]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enthymeme]]", "[[climax]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/S/sorites.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [sorites, chain argument, slippery slope, enthymeme]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Sorites

## What sorites is
<!-- type: concept -->

Sorites comes from the Greek *soros*, "heap." In English it is also called the chain argument.

It links [enthymemes](enthymeme.md) into a chain: each conclusion becomes the reason for the next. Silva's example moves from a witness's past perjury to distrust of his testimony, to the collapse of the accusation, to a call for dismissal. Sorites can also be a fallacy, because the speed of the chain leaves no time to examine the assumptions behind each link.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | so-ri'-tes |
| Greek | sorites |
| Latin | None recorded |
| English | chain argument, heap |
| Related | [Enthymeme](enthymeme.md), [climax](../figures-of-amplification/climax.md) |

## When it works and when it misfires
<!-- type: principle -->

A chain persuades by momentum, and momentum is its risk. Each link may be plausible while the chain as a whole carries a small doubt forward and multiplies it. Slowing down and examining one link is often enough to break it.

In workplace writing sorites drives budget requests and risk assessments that connect a small cause to a large outcome. Make each link checkable on its own, so a skeptical reader can test the chain one step at a time.

## Example: a chain of consequences
<!-- type: example -->

A QA lead writes a budget request: "Without a second tester, regression tests run weekly instead of daily. Weekly runs mean bugs reach staging. Bugs in staging delay releases. Delayed releases miss the contract dates with our two largest customers."

Sorites links enthymemes into a chain, each conclusion becoming the reason for the next. The chain takes a small staffing question and connects it to the outcome the budget holders care most about. Each link can be checked: test schedules, bug counts in staging, release dates and contract terms. The request is approved.

## Machine rhetorics: fluent chains
<!-- type: machine-rhetorics -->

Models produce sorites fluently, and the fluency hides weak links. Each step in a generated chain is locally plausible. Asking for evidence at each link, and marking links that have none, keeps the chain honest.

**Claim:** Models produce sorites fluently, and the fluency hides weak links.

**Grounds:** Each step in a generated chain is locally plausible, so weak links pass unnoticed.

The block below applies sorites inside a larger prompt that already states the task.

```markdown
## Principle: sorites
Build a chain of consequences from the first fact to the outcome in
the Reference section, one link per sentence.
- Give the evidence for each link.
- Mark any link that has no evidence.

## Reference: first fact and outcome
[State the starting fact, the outcome and the evidence for each step.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "sorites," rhetoric.byu.edu. CC BY 3.0.
- Silva lists no primary sources for this page.
