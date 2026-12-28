---
id: peristasis
title: Peristasis
kind: term
in_set: "[[figures-of-description]]"
names:
  greek: [peristasis]
  latin: [circumstantiae descriptio]
  english: [description of circumstances]
description: "A description of the circumstances around a person or event: time, place, occasion, background, education, habits."
answers_question: "What is peristasis, and how does it amplify?"
part_of: ["[[figures-of-description]]", "[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enargia]]", "[[chronographia]]", "[[topographia]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) N4v
  - Bullinger 456
silva_url: https://rhetoric.byu.edu/Figures/P/peristasis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [peristasis, circumstances, context, amplification]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Peristasis

## What peristasis is
<!-- type: concept -->

Peristasis comes from the Greek for "a standing around." Its Latin name is *circumstantiae descriptio*, and in English it is called description of circumstances.

It describes the circumstances attending a person or event: time, place, occasion, personal characteristics, background, education and habits. Silva places it among the [figures of amplification](../figures-of-amplification/figures-of-amplification.md), since circumstances enlarge a subject by surrounding it with detail.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | per-is'-ta-sis |
| Greek | peristasis |
| Latin | circumstantiae descriptio |
| English | description of circumstances |
| Subject and adjuncts | [Topics of invention](../topics-of-invention/topics-of-invention.md): description lists a subject's attributes, which is the work of this topic |
| Related | [Enargia](enargia.md), [chronographia](chronographia.md), [topographia](topographia.md) |

## When it works and when it misfires
<!-- type: principle -->

Circumstances change how an act is judged. A mistake made on the first day differs from the same mistake made after training. Peristasis persuades by supplying the context that tips the judgment. It misfires when the context reads as excuse-making.

In workplace writing peristasis does its work in performance reviews, incident reports and grant progress reports. List circumstances a reader can confirm, and put them before the result so the result is read in their light.

## Example: circumstances that change the weighing
<!-- type: example -->

A manager writes a quarterly performance review for a technical writer. The result alone, the release documentation delivered on time, sounds routine. The manager adds peristasis: "This quarter Riley covered two roles after a colleague left in February, onboarded a new hire in March, and still met the April release date with every API page updated."

The circumstances change how the review committee weighs the result. Delivering on time under normal conditions is expected. Delivering on time while covering a second role and training someone is a different achievement.

Each circumstance is a fact the committee can confirm, which is why it persuades. A sentence about Riley's "dedication" would not have moved the committee the same way.

## Machine rhetorics: context on demand
<!-- type: machine-rhetorics -->

Asking a model to "add context" to a claim produces peristasis, and the added circumstances may not be true. A model drafting the review above might add that Riley "worked weekends," which nobody reported. Circumstances are facts, so generated peristasis needs the same checking as any other factual addition.

**Claim:** Asking a model to add context to a claim produces peristasis, and the added circumstances may not be true.

**Grounds:** Circumstances are facts, so generated peristasis needs the same checking as any other factual addition.

The block below applies peristasis inside a larger prompt that already states the task.

```markdown
## Principle: peristasis
Add the circumstances in the Reference section to the result, so the
reader can weigh it.
- Use only circumstances listed in the Reference section.
- Put the circumstances before the result.
- Do not characterize the person. Let the circumstances speak.

## Reference: result and circumstances
[State the result and list the verified circumstances.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "peristasis," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) N4v; Bullinger 456 (cited by Silva).
