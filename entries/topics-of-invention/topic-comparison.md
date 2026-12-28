---
id: topic-comparison
title: Topic of comparison
kind: term
in_set: "[[topics-of-invention]]"
names:
  greek: []
  latin: [comparatio, similitudo]
  english: [comparison, similarity and difference, degree]
description: "Finding arguments by asking how a thing compares with others, and whether it is more or less."
answers_question: "How does the topic of comparison generate arguments?"
part_of: ["[[topics-of-invention]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[progymnasma-comparison]]", "[[syncrisis]]", "[[metaphor]]", "[[simile]]", "[[paradigma]]", "[[parabola]]"]
domain: stable
status: draft
sources:
  - Cicero, Topica 3.15-16, 10.41-11.46, 18.68-71
  - Suarez 13r-v
  - Aristotle, Rhetoric 1.7
silva_url: https://rhetoric.byu.edu/Canons/Invention/topics_of_invention/Comparison.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [comparison, analogy, similarity, difference, degree, a fortiori]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Topic of comparison

## What the topic of comparison is
<!-- type: concept -->

The topic of comparison is called comparatio or similitudo in Latin. Its two parts are similarity and difference, and degree.

Similarity and difference asks how something compares and contrasts with other things. It supports argument by analogy (if two things are alike in some ways, they are likely alike in another) and argument from a single example. Silva's example is Martin Luther King's *Letter from Birmingham Jail*, which asks whether condemning peaceful protest for provoking violence is like condemning a robbed man because his money provoked the robbery.

Degree asks about more and less. Aristotle gives its criteria: more is better than fewer, an end is better than a means, the scarce is greater than the abundant, what the learned or the majority would choose is better, and if a thing is absent where it is more likely, it is absent where it is less likely. That last is the argument *a fortiori*, "from the stronger."

## Names, subtopics and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | comparatio, similitudo |
| English | comparison, similarity and difference, degree |
| Subtopics | Similarity and difference; degree |
| Related figures | [Syncrisis](../figures-of-parallelism/syncrisis.md), [metaphor](../figures-of-comparison/metaphor.md), [simile](../figures-of-comparison/simile.md), [tropes of comparison](../figures-of-comparison/figures-of-comparison.md) |
| Related | [Comparison](../progymnasmata/progymnasma-comparison.md), [syncrisis](../figures-of-parallelism/syncrisis.md), [metaphor](../figures-of-comparison/metaphor.md), [simile](../figures-of-comparison/simile.md), [paradigma](../figures-of-comparison/paradigma.md), [parabola](../figures-of-comparison/parabola.md) |

## How to use the topic to find arguments
<!-- type: task -->

1. Find something the audience already judges, and test how closely it resembles your subject.
2. Name the differences an opponent would raise, and decide whether they break the comparison.
3. Ask whether your subject is more or less of the quality in question than the comparison case.
4. Use the a fortiori form when the stronger case is already accepted: if even this holds, then surely that does.

## When the topic helps and when it misleads
<!-- type: principle -->

Comparison carries a judgment from a familiar case to an unfamiliar one, which is why King's analogies persuade. It fails when the differences matter more than the likeness, and audiences are quick to point them out. Degree has its own trap, since a claim that one thing is greater needs a measure both sides accept.

In workplace writing comparison turns up in business cases, priority calls and arguments that a neglected problem deserves the care already given to a familiar one. State the likeness, then name the differences an opponent would raise and show why they do not break it.

## Example: arguing from the lesser to the greater
<!-- type: example -->

An accessibility lead argues for fixing screen reader problems on the checkout page: "We wouldn't ship a page that broke for a tenth of our users on one browser. Screen reader users are a larger group than that, by our own analytics, and the checkout page breaks for all of them."

The topic of comparison includes similarity and difference, and degree: the greater and the lesser. The argument goes from a case the team already accepts, fixing a browser bug that affects 10 percent, to one it has neglected, a bug affecting a larger group completely. The comparison is fair because both are groups of users who cannot complete checkout. The fix is scheduled for the next sprint.

## Machine rhetorics: analogies on demand
<!-- type: machine-rhetorics -->

Models generate analogies fluently and rarely test them for breaking differences. The topic of comparison includes difference as well as similarity. A prompt that asks for the analogy and then for the differences that might break it produces a sounder argument.

**Claim:** Models generate analogies fluently and rarely test them for breaking differences.

**Grounds:** The topic of comparison includes difference, which a model asked only for an analogy will skip.

The block below applies topic of comparison inside a larger prompt that already states the task.

```markdown
## Principle: topic of comparison
Argue from the case the audience accepts to the case in the Reference
section, then list any difference that could break the comparison.
- State the accepted case and the new case.
- Say why the new case is equal or greater.
- Name the strongest difference and answer it.

## Reference: cases
[Describe the accepted case and the new case, with numbers.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Comparison," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *Topica* 3.15-16, 10.41-11.46, 18.68-71; Suarez 13r-v (cited by Silva); Aristotle, *Rhetoric* 1.7 for the criteria of degree.
