---
id: topic-relationship
title: Topic of relationship
kind: term
in_set: "[[topics-of-invention]]"
names:
  greek: []
  latin: [relatio]
  english: [relationship, cause and effect, antecedent and consequence, contraries, contradictions]
description: "Finding arguments in causes and effects, antecedents and consequences, contraries and contradictions."
answers_question: "How does the topic of relationship generate arguments?"
part_of: ["[[topics-of-invention]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enthymeme]]", "[[antitheton]]", "[[enantiosis]]", "[[contrarium]]", "[[in-utramque-partem]]", "[[deliberative]]", "[[judicial]]", "[[stasis]]"]
domain: stable
status: draft
sources:
  - Cicero, Topica 3.17-23, 11.47-51, 15.58-18.67
silva_url: https://rhetoric.byu.edu/Canons/Invention/topics_of_invention/Relationship.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [cause and effect, antecedent and consequence, contraries, contradictions, enthymeme]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Topic of relationship

## What the topic of relationship is
<!-- type: concept -->

The topic of relationship is called relatio in Latin. It gathers four kinds of argument: cause and effect, antecedent and consequence, contraries, and contradictions.

Cause and effect considers the effects of a cause or the causes of an effect. It serves [deliberative oratory](../branches-of-oratory/deliberative.md), which weighs the effects of proposals, and [judicial oratory](../branches-of-oratory/judicial.md), which investigates the causes of a present effect such as a crime. Antecedent and consequence considers what follows from a condition, whether or not the condition causes it. It often takes an "if...then" form and is close to the [enthymeme](../figures-of-reasoning/enthymeme.md).

Contraries considers opposites of the same kind, so that one can prove a claim by discrediting its contrary ("Self-control is beneficial because licentiousness is harmful"). As a figure of thought this is [antitheton](../figures-of-reasoning/antitheton.md). Contradictions deals with denial rather than opposition, often as an either/or, and helps set up the issue in [stasis](../canons-of-rhetoric/stasis.md).

## Names, subtopics and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | relatio |
| English | relationship, cause and effect, antecedent and consequence, contraries, contradictions |
| Subtopics | Cause and effect; antecedent and consequence; contraries; contradictions |
| Related figures | [Figures of reasoning](../figures-of-reasoning/figures-of-reasoning.md), [antitheton](../figures-of-reasoning/antitheton.md), [enantiosis](../figures-of-reasoning/enantiosis.md), [contrarium](../figures-of-reasoning/contrarium.md), [synoeciosis](../figures-of-semantic-inversion/synoeciosis.md), [apagoresis](../figures-of-pathos/apagoresis.md), [cataplexis](../figures-of-pathos/cataplexis.md), [enumeratio](../figures-of-amplification/enumeratio.md) |
| Related | [Enthymeme](../figures-of-reasoning/enthymeme.md), [antitheton](../figures-of-reasoning/antitheton.md), [enantiosis](../figures-of-reasoning/enantiosis.md), [contrarium](../figures-of-reasoning/contrarium.md), [in utramque partem](../figures-of-balance/in-utramque-partem.md), [deliberative oratory](../branches-of-oratory/deliberative.md), [judicial oratory](../branches-of-oratory/judicial.md), [stasis](../canons-of-rhetoric/stasis.md) |

## How to use the topic to find arguments
<!-- type: task -->

1. Trace the subject's causes, and its likely effects.
2. State the conditions under which your conclusion follows, in an if-then form.
3. Name the contrary of your claim and show what is wrong with it.
4. Where the issue is a yes or no, frame the contradiction plainly so the audience sees the choice.

## When the topic helps and when it misleads
<!-- type: principle -->

Causal and conditional arguments are the backbone of persuasion about the future. They fail through the familiar fallacies: mistaking sequence for cause, ignoring other causes, and treating contraries as if no middle ground existed. A conditional argument is only as good as its condition, so the reader needs to know when the "if" actually holds.

In workplace writing these arguments carry business cases, incident reviews and proposals for new process. Back each causal claim with the team's own data, and name the other causes a skeptic would raise.

## Example: an argument from cause and effect
<!-- type: example -->

An engineering lead argues for mandatory code review: "If every change gets a second reader, most defects are caught before release. Skipping review does not save time; it moves the time to the incident queue. Last quarter, 70 percent of our incidents came from unreviewed changes."

The topic of relationship includes cause and effect, antecedent and consequence, contraries and contradictions. The lead argues from cause to effect, then backs the causal claim with the team's own data. The data is what makes the cause credible. Review becomes mandatory the next week.

## Machine rhetorics: confident causation
<!-- type: machine-rhetorics -->

Generated text states causal claims more confidently than the evidence warrants. "X leads to Y" is easy to write. The topic of relationship is strongest when each causal claim is backed by data, and a prompt can ask for that.

**Claim:** Generated text states causal claims more confidently than the evidence warrants.

**Grounds:** Causal phrasing is easy to produce, and it carries weight whether or not evidence supports it.

The block below applies topic of relationship inside a larger prompt that already states the task.

```markdown
## Principle: topic of relationship
State each causal claim in the Reference section with the evidence for
it, and mark any claim without evidence.
- Use "because" or "leads to" only where evidence is given.
- Name the evidence in the same sentence.

## Reference: claims and evidence
[List each causal claim and its evidence.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Relationship," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *Topica* 3.17-23, 11.47-51, 15.58-18.67 (cited by Silva).
