---
id: anticategoria
title: Anticategoria
kind: term
in_set: "[[figures-of-refutation]]"
names:
  greek: [anticategoria]
  latin: [tu quoque, accusatio adversa, translatio in adversarium]
  english: [counter charge]
description: "A retort that turns the opponent's accusation back on them."
answers_question: "What is anticategoria, and why is a counter-accusation risky?"
part_of: ["[[figures-of-refutation]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metastasis]]", "[[refutatio]]"]
domain: stable
status: draft
sources:
  - Bullinger, Figures of Speech Used in the Bible 966
silva_url: https://rhetoric.byu.edu/Figures/A/anticategoria.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [anticategoria, tu quoque, counter charge, retort]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Anticategoria

## What anticategoria is
<!-- type: concept -->

Anticategoria comes from the Greek for "counter charge." Its Latin names are *tu quoque*, "you, too," *accusatio adversa* and *translatio in adversarium*.

It turns an opponent's accusation back on them. It is close to [metastasis](metastasis.md), which turns an opponent's arguments rather than a charge.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | an'-ti-cat-e-gor'-i-a |
| Greek | anticategoria |
| Latin | tu quoque, accusatio adversa, translatio in adversarium |
| English | counter charge |
| Related | [Metastasis](metastasis.md), [refutatio](../parts-of-an-oration/refutatio.md) |

## When it works and when it misfires
<!-- type: principle -->

A counter-charge can expose hypocrisy, but it does not answer the original charge. Audiences notice when "you did it too" replaces a defense. The move earns its place only when the double standard is itself the issue, as when a rule has never been enforced.

In a code review, a dispute with a vendor or a reply to criticism, answer the charge first. Raise the counter-charge only if it points to a rule or process that needs fixing.

## Example: a counter-charge that changes nothing
<!-- type: example -->

In a code review, a reviewer flags that a pull request has no tests. The author replies: "Your change last week didn't have tests either." Both points are true, and the missing tests are still missing.

Anticategoria turns an accusation back on the accuser. It can expose a double standard, and sometimes that is the real issue. Here it only deflects.

The team lead steps in: both changes need tests, and the team agrees to a check that blocks merges without them. The counter-charge was useful only because it revealed that the rule had never been enforced.

## Machine rhetorics: whataboutism
<!-- type: machine-rhetorics -->

Anticategoria is the classical name for what online discourse calls whataboutism. Both deflect a charge by pointing to the accuser. A model can help a moderator or manager recognize the move and redirect to the original issue.

**Claim:** Anticategoria is the classical name for what online discourse calls whataboutism.

**Grounds:** Both deflect a charge by pointing to the accuser's conduct instead of answering it.

The block below applies anticategoria inside a larger prompt that already states the task.

```markdown
## Principle: anticategoria
Identify any reply in the thread that answers a charge by accusing the
accuser, and draft a response that returns to the original issue.
- Quote the counter-charge.
- State the original issue plainly.
- If the counter-charge reveals a real double standard, name it
  separately.

## Reference: thread
[Paste the exchange.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "anticategoria," rhetoric.byu.edu. CC BY 3.0.
- Bullinger 966 (cited by Silva).
