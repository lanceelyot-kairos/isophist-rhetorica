---
id: amplification
title: Amplification
kind: term
in_set: "[[general-strategies]]"
names:
  greek: []
  latin: [amplificatio, dilatatio sermonis]
  english: [amplification, expansion]
description: "The general strategy of expanding on a subject, both a family of figures and a basic method of rhetorical training."
answers_question: "What does amplification mean as a general rhetorical strategy?"
part_of: ["[[general-strategies]]"]
precedes: []
follows: []
opposes: ["[[abbreviation]]"]
prepares_for: []
employs: []
related: ["[[figures-of-amplification]]", "[[copia]]", "[[addition]]", "[[auxesis]]", "[[rhetorical-exercises]]"]
domain: stable
status: draft
sources:
  - Cicero, De Oratore 3.26.104-3.27.105
  - Sherry (1550) 70
  - Peacham (1577) N2r
  - Vives (dilatatio sermonis) 112-117
silva_url: https://rhetoric.byu.edu/General_Rhetorical_Strategies/Amplification.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [amplification, amplificatio, expansion, copia, general strategies]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Amplification

## What amplification is
<!-- type: concept -->

Amplification, in Latin *amplificatio*, is also called expansion. Vives called it *dilatatio sermonis*.

As a general strategy, amplification names three things. It is a family of figures, gathered here as the [figures of amplification](../figures-of-amplification/figures-of-amplification.md). It is a basic method of [rhetorical pedagogy](../rhetorical-pedagogy/rhetorical-pedagogy.md), closely tied to [copia](../rhetorical-pedagogy/copia.md) and paired with its companion strategy, [abbreviation](abbreviation.md). And it is a general figure by which any subject is expanded.

Amplification sometimes carried the narrower sense of heightening emotional appeal, but in the schools it more often meant composing variously on a theme taken from a model.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | amplificatio, dilatatio sermonis |
| English | amplification, expansion |
| Three senses | A family of figures; a training method paired with abbreviation; any expansion of a subject |
| Narrow sense | Heightening pathos; see [auxesis](../figures-of-amplification/auxesis.md) |
| Related | [Figures of amplification](../figures-of-amplification/figures-of-amplification.md), [copia](../rhetorical-pedagogy/copia.md), [addition](addition.md), [auxesis](../figures-of-amplification/auxesis.md), [rhetorical exercises](../rhetorical-pedagogy/rhetorical-exercises.md) |

## How to use amplification
<!-- type: task -->

1. Take a short model passage or claim.
2. Expand it by addition: definitions, causes, examples, comparisons, consequences.
3. Use the [topics of invention](../topics-of-invention/topics-of-invention.md) as a checklist for what to add.
4. Cut back to the expansions that serve the audience.

## When it works and when it misfires
<!-- type: principle -->

Amplification gives a point the space and weight it deserves. It becomes padding when the expansion serves the writer's word count instead of the reader's understanding. Expansion that restates the claim in new words, rather than adding facts, makes a point feel weaker the longer it runs.

In product updates and proposals, amplify the claims readers will act on. Each added sentence should answer a question the reader would ask next, such as how something was measured or who benefits.

## Example: one claim amplified into a paragraph
<!-- type: example -->

A product update says: "The new search is faster." A writer amplifies it: "We measured search response on 10,000 real queries. The median dropped from 1.8 seconds to 0.4. The biggest gain is for teams with more than 50,000 documents, who were waiting up to six seconds. Those teams can now search as they type."

Amplification develops a claim so its weight is felt. Each added sentence answers a question the reader would have: how was it measured, how much faster, who benefits most and what can they do now. The amplified version persuades. The one-line version only informs.

## Machine rhetorics: amplification as default output
<!-- type: machine-rhetorics -->

Language models amplify by default, which makes [abbreviation](abbreviation.md) the more valuable instruction. But default amplification adds generic detail. Real amplification adds the specific facts that answer the reader's next questions.

**Claim:** Language models amplify by default, which makes abbreviation the more valuable instruction.

**Grounds:** Default amplification adds generic detail rather than the specific facts that answer the reader's questions.

The block below applies amplification inside a larger prompt that already states the task.

```markdown
## Principle: amplification
Amplify the claim in the Reference section by answering, in order: how
it was measured, how much, who benefits most and what they can now do.
- Use only facts from the Reference section.

## Reference: claim and facts
[State the claim and the supporting facts.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Amplification," rhetoric.byu.edu. CC BY 3.0.
