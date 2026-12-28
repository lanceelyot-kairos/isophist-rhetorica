---
id: sarcasmus
title: Sarcasmus
kind: term
in_set: "[[figures-of-semantic-inversion]]"
names:
  greek: [sarcasmus, sarkasmos]
  latin: [amara irrisio]
  english: [sarcasm, the bitter taunt]
description: "Mockery, verbal taunts or bitter irony."
answers_question: "What is sarcasmus, and how does it differ from irony?"
part_of: ["[[figures-of-semantic-inversion]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[irony]]", "[[mycterismus]]", "[[asteismus]]", "[[epiplexis]]"]
domain: stable
status: draft
sources:
  - Bede 616
  - Susenbrotus (1540) 15-16
  - Sherry (1550) 46
  - Peacham (1577) D3v
  - Puttenham (1589) 200
  - Day (1599) 80
silva_url: https://rhetoric.byu.edu/Figures/S/sarcasmus.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [sarcasm, sarcasmus, taunt, irony]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Sarcasmus

## What sarcasmus is
<!-- type: concept -->

Sarcasmus comes from the Greek for "tearing flesh." It is also spelled sarkasmos. Its Latin name is *amara irrisio*, its English name is sarcasm, and Puttenham called it "the bitter taunt."

It is mockery, taunting or bitter irony. Silva's examples are the taunt at the cross ("If you be the son of God, descend from the cross") and Cleopatra mocking Antony's messages from Rome. The difference from plain [irony](irony.md) is the intent to wound.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | sar-kaz'-mus |
| Greek | sarcasmus, sarkasmos |
| Latin | amara irrisio |
| English | sarcasm, the bitter taunt |
| Topic of invention | Contraries and contradictions, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Irony](irony.md), [mycterismus](mycterismus.md), [asteismus](../figures-of-wordplay/asteismus.md), [epiplexis](../figures-of-pathos/epiplexis.md) |

> [!note] For Lance
> Silva's page is titled sarcasm. The entry uses the classical name, with sarcasm as its English name.

## When it works and when it misfires
<!-- type: principle -->

Sarcasm can bond a group against an outsider, which is part of its pull. Among people who know each other well, it can even read as affection. The same line misfires as soon as it reaches someone without that history.

In written workplace communication it is the figure most likely to be read as hostile and least likely to be read as intended. The cost falls hardest on readers with less power, such as a junior colleague reading a review comment, so a plain request is the safer form.

## Example: a nudge read as contempt
<!-- type: example -->

A senior developer leaves a code review comment: "Love how this function does nine things." The writer means it as a nudge. The junior author reads contempt and doesn't open another pull request for a week.

Sarcasmus is mockery or bitter irony. In speech, among people who know each other well, a sarcastic line can be affectionate. In written review comments, read by someone with less power and less context, it lands harder than intended. The team lead suggests the plain version: "Could we split this into smaller functions? It handles parsing, validation and saving, which makes it hard to test."

## Machine rhetorics: tone detection
<!-- type: machine-rhetorics -->

Models flag obvious sarcasm in text but miss it when it depends on shared history. Tone-checking tools are a useful first pass on review comments and messages to junior colleagues. The writer still decides.

**Claim:** Models flag obvious sarcasm in text but miss it when it depends on shared history.

**Grounds:** Tone-checking tools catch overt sarcasm and miss the kind that depends on context.

The block below applies sarcasmus inside a larger prompt that already states the task.

```markdown
## Principle: sarcasmus
Check the comments for sarcasm and rewrite any you find as plain,
specific requests.
- Quote each sarcastic comment.
- Give a plain version that states the problem and the request.

## Reference: comments
[Paste the review comments.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "sarcasm," rhetoric.byu.edu. CC BY 3.0.
- Bede 616; Susenbrotus (1540) 15-16; Sherry (1550) 46 ("amara irrisio"); Peacham (1577) D3v; Puttenham (1589) 200 ("the bitter taunt"); Day (1599) 80 (cited by Silva).
