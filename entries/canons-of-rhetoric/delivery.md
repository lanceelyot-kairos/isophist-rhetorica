---
id: delivery
title: Delivery
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: [hypokrisis]
  latin: [actio, pronuntiatio]
  english: [delivery, performance]
description: "The canon concerned with presenting discourse, originally voice and gesture, now any public presentation of a text."
answers_question: "What is delivery as a canon, and how does it apply to written and digital texts?"
position: 5
part_of: ["[[canons-of-rhetoric]]"]
precedes: []
follows: ["[[memory]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[style]]", "[[pathos]]", "[[ethos]]", "[[invention]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.1.3-9
  - Cicero, De Inventione 1.7
  - Cicero, De Oratore 3.11.40-3.12.46
silva_url: https://rhetoric.byu.edu/Canons/Delivery.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [delivery, actio, hypokrisis, performance, presentation]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Delivery

## What delivery is
<!-- type: concept -->

Delivery is *hypokrisis* in Greek, a word that means "acting," and *actio* or *pronuntiatio* in Latin.

It concerns how something is presented. Rhetoric borrowed from acting its attention to voice and gesture. In antiquity delivery was thought to shape a speech's meaning and effect, especially through [pathos](../persuasive-appeals/pathos.md).

Delivery originally meant oral performance in public, but Silva notes it can be read more broadly as the public presentation of discourse, oral or written. It bears on [ethos](../persuasive-appeals/ethos.md) and pathos as [invention](invention.md) bears on logos.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | hypokrisis |
| Latin | actio, pronuntiatio |
| English | delivery, performance |
| Related | [Style](style.md), [pathos](../persuasive-appeals/pathos.md), [ethos](../persuasive-appeals/ethos.md) |

## When it works and when it misfires
<!-- type: principle -->

Delivery decides whether a well-made text reaches its audience as intended. It misfires when a message reaches the right people in the wrong place or at the wrong moment, or when the format hides the one detail they need.

For written and digital texts it covers format, channel, timing and design. In the workplace that means choosing, for each audience, where and when it will meet the message, and putting the key fact where it will be seen first.

## Example: one policy change, three deliveries
<!-- type: example -->

A company changes its expense policy: receipts are now required for anything over $25, down from $75. The content fits in one sentence, but it has to reach three groups who meet it in different places.

For managers, the delivery is a short post in the leadership channel on Monday morning, with the date the rule takes effect and a line they can forward. For employees, it is an updated help-center article, with the new threshold in the first line and a table of examples, linked from the expense tool itself at the moment someone submits a claim. For new hires, it is one slide in the onboarding video. The finance team measures success by how many claims come back for missing receipts in the first month, and the number depends far more on where and when each group met the rule than on how the rule was worded.

## Machine rhetorics: delivery to an answer engine
<!-- type: machine-rhetorics -->

An employee asks an AI assistant, "Do I need a receipt for a $40 lunch?" The assistant retrieves the old help article, which still says $75 in a paragraph halfway down, and answers no. The new article exists, but its threshold sits inside an image of a table, which the retrieval system cannot read. Delivery to a machine reader decided the answer.

**Claim:** For content that AI systems will retrieve and summarize, delivery includes structure and markup, not only visual design.

**Grounds:** Clear headings, consistent terms and structured data make content easier for search and answer engines to parse, which is the premise of answer engine optimization.

**Qualifier:** Structure helps a system find the right passage. Retiring the outdated page matters just as much.

The block below applies delivery inside a larger prompt that already states the task.

```markdown
## Principle: delivery
Deliver this content so that both people and retrieval systems can
find the key fact.
- State the key fact in plain text in the first two sentences, not in
  an image or table alone.
- Use one heading per question a reader is likely to ask.
- Say what this replaces and the date it takes effect.

## Reference: the change
[State the old rule, the new rule and the date it takes effect.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "delivery," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 3.1.3-9; Cicero, *De Inventione* 1.7; *De Oratore* 3.11.40-3.12.46 (cited by Silva).
