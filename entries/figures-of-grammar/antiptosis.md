---
id: antiptosis
title: Antiptosis
kind: term
in_set: "[[figures-of-grammar]]"
names:
  greek: [antiptosis]
  latin: [casus pro casu]
  english: [case for case]
description: "A kind of enallage that substitutes one grammatical case for another."
answers_question: "What is antiptosis?"
part_of: ["[[figures-of-grammar]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enallage]]", "[[ellipsis]]"]
domain: stable
status: draft
sources:
  - Sherry (1550) 31
  - Peacham (1577) H3r
silva_url: https://rhetoric.byu.edu/Figures/A/antiptosis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [antiptosis, case, pronouns, enallage]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Antiptosis

## What antiptosis is
<!-- type: concept -->

Antiptosis is Greek for "case in exchange." Its Latin name is *casus pro casu*, "case for case."

It is a kind of [enallage](enallage.md) that puts one grammatical case in place of another. In English this shows only in pronouns. Silva's example, "Me Jane, Tarzan," uses "me" for "I" (and also drops "am," an [ellipsis](../figures-of-omission/ellipsis.md)).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | an-tip-to'-sis |
| Greek | antiptosis |
| Latin | casus pro casu |
| English | case for case |
| Related | [Enallage](enallage.md), [ellipsis](../figures-of-omission/ellipsis.md) |

## When it works and when it misfires
<!-- type: principle -->

In English, case swaps mostly signal voice: dialect, informality or character. "Me and her went" sounds casual. "It is I" sounds formal. Writers choose between them to match a register.

## Example: dialogue that keeps its register
<!-- type: example -->

A company writes training scripts for new support agents. In one script a customer says, "Me and my manager both tried that already." An editor wants to correct it to "My manager and I." The training lead keeps it.

The case swap marks the speech as natural. New agents need to practice with customers who sound like real customers, and a corrected version would make the scenario feel staged. The agents' own replies in the script use standard grammar, so the contrast also teaches register: the customer can talk however they talk. The agent's reply should be clear and correct.

## Machine rhetorics: correction by default
<!-- type: machine-rhetorics -->

Models correct case swaps by default, which flattens dialogue. When writing scripts or personas, the speaker's register has to be asked for explicitly, so the generated dialogue keeps its antiptosis.

**Claim:** Models correct case swaps by default, which flattens dialogue.

**Grounds:** When writing scripts or personas, ask for the speaker's register explicitly so the generated dialogue keeps its antiptosis.

The block below applies antiptosis inside a larger prompt that already states the task.

```markdown
## Principle: antiptosis
Write the customer's lines in the register described in the Reference
section, including nonstandard grammar where natural.
- Keep the agent's lines in standard grammar.
- Do not correct the customer's speech.

## Reference: speakers
[Describe each speaker's register and background.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "antiptosis," rhetoric.byu.edu. CC BY 3.0.
- Sherry (1550) 31 ("antiptosis," "casus pro casu"); Peacham (1577) H3r (cited by Silva).
