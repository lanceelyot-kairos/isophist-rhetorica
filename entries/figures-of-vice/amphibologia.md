---
id: amphibologia
title: Amphibologia
kind: term
in_set: "[[figures-of-vice]]"
names:
  greek: [amphibologia, amphibology]
  latin: [ambiguitas]
  english: [the ambiguous, ambiguous]
description: "Ambiguity of grammatical structure, often caused by punctuation."
answers_question: "What is amphibologia, and how does sentence structure create ambiguity?"
part_of: ["[[figures-of-vice]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[cacosyntheton]]", "[[hyperbaton]]", "[[skotison]]"]
domain: stable
status: draft
sources:
  - Sherry (1550) 33
  - Peacham (1577) G1r
silva_url: https://rhetoric.byu.edu/Figures/A/amphibologia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [amphibologia, amphiboly, ambiguity, punctuation, vice]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Amphibologia

## What amphibologia is
<!-- type: concept -->

Amphibologia comes from the Greek for "thrown on both sides." It is also called *amphibology*, its Latin name is *ambiguitas*, and in English it is the ambiguous.

It is ambiguity of grammatical structure, often caused by mispunctuation. Silva gives no example. The classic one is a sentence that parses two ways, such as "Let's eat, Grandma" against "Let's eat Grandma." Where [acyrologia](acyrologia.md) is the wrong word, amphibologia is the right words in a structure that allows two readings.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | am'-fi-bo-lo'-gi-a |
| Greek | amphibologia, amphibology |
| Latin | ambiguitas |
| English | the ambiguous, ambiguous |
| Related | [Cacosyntheton](../figures-of-order/cacosyntheton.md), [hyperbaton](../figures-of-order/hyperbaton.md), [skotison](skotison.md) |

## When it works and when it misfires
<!-- type: principle -->

Structural ambiguity hides from the writer, who knows the intended reading, and trips the reader, who does not. It matters most where readers act on the text: instructions, policies, contracts. Rereading rarely catches it, because the writer's own reading comes first every time.

In a procedure or policy, attach each condition to its own action, one sentence per condition. Asking someone who did not write the text to say what it tells them to do is a quick test.

## Example: a step that parses two ways
<!-- type: example -->

A support procedure says: "Notify the manager and the customer if the order is late." Does the condition apply to both notices, or only to the customer? Agents split: some notify the manager about every order, others only about late ones.

Amphibologia is ambiguity of grammatical structure. The fix is to split the sentence so each condition is attached to its action: "If the order is late, notify the customer. Notify the manager of every late order at the end of the shift." Two sentences, one reading each. The team finds four more ambiguous steps in the same procedure once it starts looking.

## Machine rhetorics: ambiguity in prompts
<!-- type: machine-rhetorics -->

Amphibologia in a prompt produces inconsistent output, since a model may take either reading on different runs. A prompt that says "summarize the reports and the emails from last week" may or may not limit the reports to last week. Splitting conditions into their own sentences makes output consistent.

**Claim:** Amphibologia in a prompt produces inconsistent output, since a model may take either reading.

**Grounds:** A structurally ambiguous instruction can be parsed differently from one run to the next.

The block below applies amphibologia inside a larger prompt that already states the task.

```markdown
## Principle: amphibologia
Check each instruction for conditions or modifiers that could attach
to more than one part, and rewrite it as separate sentences.
- Quote each ambiguous sentence and give both readings.
- Give the rewritten version.

## Reference: instructions
[Paste the procedure or prompt.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "amphibologia," rhetoric.byu.edu. CC BY 3.0.
- Sherry (1550) 33 ("amphibologia," "ambiguitas"); Peacham (1577) G1r (cited by Silva).
