---
id: enthymeme
title: Enthymeme
kind: term
in_set: "[[figures-of-reasoning]]"
names:
  greek: [enthymeme]
  latin: [conclusio]
  english: [rhetorical syllogism, truncated syllogism]
description: "The informal reasoning of rhetoric: a conclusion joined to a reason, with one premise left implied."
answers_question: "What is an enthymeme, and why does leaving a premise unstated persuade?"
part_of: ["[[figures-of-reasoning]]", "[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[sorites]]", "[[syllogismus]]", "[[aetiologia]]", "[[logos]]", "[[chiasmus]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.30.41 (conclusio)
  - Quintilian 5.14.24
silva_url: https://rhetoric.byu.edu/Figures/E/enthymeme.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [enthymeme, syllogism, premise, logos, argument]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Enthymeme

## What enthymeme is
<!-- type: concept -->

Enthymeme comes from the Greek for "a thought" or "a consideration." Its Latin name is *conclusio*, and in English it is also called the rhetorical syllogism.

It is the reasoning typical of rhetoric. It is often called a truncated syllogism: one premise of the full logical form is left unstated, and what remains is usually a conclusion coupled with a reason. "We cannot trust this man, for he has perjured himself" omits the major premise that perjurers cannot be trusted. Linked enthymemes make a [sorites](sorites.md).

A second, narrower sense is a figure that draws a conclusion from the truth of its contrary ("If to be foolish is evil, then it is virtuous to be wise").

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | en'-thy-meem |
| Greek | enthymeme |
| Latin | conclusio |
| English | rhetorical syllogism, truncated syllogism |
| Topic of invention | Cause and effect, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| See also | [Logos](../persuasive-appeals/logos.md) |
| Related | [Sorites](sorites.md), [syllogismus](syllogismus.md), [aetiologia](aetiologia.md), [logos](../persuasive-appeals/logos.md), [chiasmus](../figures-of-order/chiasmus.md) |

## How to test an enthymeme
<!-- type: task -->

1. State the conclusion and the reason given for it.
2. Write out the premise that connects them, which the speaker left unstated.
3. Ask whether this audience accepts that premise without being told.
4. If they do not, state it and support it.

## When it works and when it misfires
<!-- type: principle -->

**Claim:** The enthymeme persuades because the audience supplies the missing premise themselves.

**Grounds:** Aristotle treated it as the body of rhetorical proof, and the handbooks after him followed.

**Warrant:** A conclusion the audience completes feels like their own.

**Qualifier:** That only works when the missing premise is one they already hold. When it is not, the argument has a gap the audience may not notice, which is why the enthymeme is also where much manipulation hides.

## Example: an argument with a premise left out
<!-- type: example -->

In a design review, a product designer says: "We should drop the second confirmation step. Support tickets about it have tripled since launch." The unstated premise is that support volume measures user frustration, and that frustration outweighs the step's protection against mistakes.

The enthymeme persuades the room quickly, because most people accept the unstated premise. One engineer does not: the second step exists to prevent accidental deletions, and tickets about deletions would be worse. Stating the premise exposes the real trade-off, and the team keeps the step but rewrites it.

## Machine rhetorics: missing premises
<!-- type: machine-rhetorics -->

Enthymemes in generated text often rest on premises no one checked, because the model was never asked to state them. "Because" clauses carry hidden assumptions. Asking a model to state the unstated premise of an argument is a quick and useful check.

**Claim:** Enthymemes in generated text often rest on premises no one checked, because the model was never asked to state them.

**Grounds:** "Because" clauses carry hidden assumptions that readers may not share.

The block below applies enthymeme inside a larger prompt that already states the task.

```markdown
## Principle: enthymeme
For each argument in the draft, state the unstated premise it depends
on.
- Write each premise as a full sentence.
- Mark any premise the reader might not accept.

## Reference: draft
[Paste the argument.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "enthymeme," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.30.41 ("conclusio"); Quintilian 5.14.24 (cited by Silva). Aristotle, *Rhetoric* 1.1-2, for the enthymeme as the body of proof (our addition).
