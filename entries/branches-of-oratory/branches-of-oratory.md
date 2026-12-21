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

Classical rhetoric divided oratory into three branches or kinds of causes (*genera causarum*). Aristotle tied each to a time, a purpose and its own special topics of invention. Students learned to recognize the right branch both to analyze speeches and to compose them.

Silva notes that the three do not cover every kind of discourse; Quintilian listed many other divisions. They persist because they map onto common social situations where persuasion matters.

## The terms in this set
<!-- type: reference; part: members -->

| Branch | Time | Purpose | Special topics |
|---|---|---|---|
| [Judicial oratory](judicial.md) | Past | Accuse or defend | Justice and injustice |
| [Deliberative oratory](deliberative.md) | Future | Urge or dissuade | The good and the unworthy; the advantageous and the disadvantageous |
| [Epideictic oratory](epideictic.md) | Present | Praise or blame | Virtue and vice |

## Using the set today
<!-- type: principle -->

Naming the branch clarifies what a text must do. Our reading: many professional genres map cleanly. Incident reviews lean judicial, proposals deliberative and award citations epideictic. Texts that mix branches without noticing often confuse their readers.

## Example: one failed release, three branches
<!-- type: example -->

Our reading, not Silva's. A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. The same event calls for three different documents, one per branch.

**Judicial: the incident review.** The review looks back and asks whether the team followed its own rules. It sets the events against a standard, the release checklist, and finds where they parted: "Step 6 requires a second reviewer to run the install steps on a clean machine. On November 3 that step was marked done, but the reviewer checked the text without running it." The review's job ends with that finding. It assigns no blame to a person and proposes no fix, because either move would change its question.

**Deliberative: the proposal.** A week later the team lead writes to the director about what to do next. The proposal looks forward and weighs options by their consequences: keep the manual check and enforce it, or add an automated test that runs every install guide against the current build. "The test costs about two days of engineering time to set up. One weekend like November 3 cost support roughly three days. I recommend the test, with a decision by December 15 so it is in place for the January release." The reader comes away knowing what to choose and why.

**Epideictic: the recognition note.** The writer who rebuilt the guide on Saturday morning gets a note in the team channel. It speaks to the present and names a value the team wants to keep: "Priya had a corrected guide live by 9 a.m. and posted the steps she tested, so support could link to it with confidence. That is the habit we want: fix it, then show how you know it works." Praise works here because it holds up a standard others can follow.

**When the branches blur.** Suppose the incident review ends with "Thanks to Priya for her quick fix, and we should probably automate this." Each half belongs to another document. The thanks sits awkwardly next to a finding of process failure, and the recommendation arrives without the cost comparison a decision needs. Splitting the three lets each one do its own job.

## Machine rhetorics: naming the branch in a prompt
<!-- type: machine-rhetorics -->

Our reading. Ask a model to "write up the November 3 release problem" and it has to guess the branch. A common result mixes all three: a timeline, a few recommendations and a closing thank-you, none of them developed. Naming the branch tells the model which time frame to work in, what to measure against and what to leave out.

**Claim:** A prompt that names the branch, states its standard and says what to exclude gets a draft that stays inside one branch.

**Qualifier:** This is a pattern from practice, not a tested result. Check the draft against the block's exclusions.

The block below applies the term in the information-typed structure used across this knowledge base. Drop it into a larger prompt that already supplies the task and the source material.

```markdown
## Principle: branch of oratory
This document is judicial. It looks at the past and asks whether
what happened met a standard.
- Judge the events against the standard in the Reference section.
- State each finding as: what the standard required, what happened,
  where they differ.
- Leave out recommendations. If one comes up, list it under
  "For a later proposal" at the end.
- Leave out praise or blame of individuals. Assess actions and process.

## Reference: the standard
[Paste the checklist, policy or agreement the events are measured against.]
```

To apply another branch, change the Principle lines.

| Branch | Time and question | Measure against | Leave out |
|---|---|---|---|
| [Judicial](judicial.md) | Past: did it meet the standard? | A rule, policy or agreement | Recommendations, praise and blame |
| [Deliberative](deliberative.md) | Future: what should we do? | Costs, risks and gains of each option | Fault-finding about the past |
| [Epideictic](epideictic.md) | Present: what do we value here? | A named value the reader shares | Policy proposals and verdicts |

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "branches of oratory," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 1.3; Cicero, *Topica* 23.91; Quintilian 3.4 (cited by Silva).
