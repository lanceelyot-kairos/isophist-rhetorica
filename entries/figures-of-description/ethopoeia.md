---
id: ethopoeia
title: Ethopoeia
kind: term
in_set: "[[figures-of-description]]"
names:
  greek: [ethopoeia, aetopeia]
  latin: [moralis confictio]
  english: [description of manners]
description: "The description and portrayal of a person's character: natural tendencies, manners and affections."
answers_question: "What is ethopoeia as a figure, and how does it relate to the impersonation exercise?"
part_of: ["[[figures-of-description]]", "[[enargia]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[characterismus]]", "[[prosopopoeia]]", "[[sermocinatio]]", "[[enargia]]", "[[progymnasma-impersonation]]"]
domain: stable
status: draft
sources:
  - Aquila Romanus 4
  - Isidore 2.14.1-2
  - Sherry (1550) 67
silva_url: https://rhetoric.byu.edu/Figures/E/ethopoeia.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [ethopoeia, character, manners, impersonation]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Ethopoeia

## What ethopoeia is
<!-- type: concept -->

Ethopoeia comes from the Greek *ethos*, "character," and *poeia*, "making." It is also spelled aetopeia. Its Latin name is *moralis confictio*, and in English it is called description of manners.

It describes and portrays a person's character: their tendencies, manners and feelings. Silva treats it as a kind of [enargia](enargia.md) and points to the [progymnasmata](../progymnasmata/progymnasmata.md) exercise in [impersonation](../progymnasmata/progymnasma-impersonation.md), where students write what a given person would say in a given situation.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | e-tho-po'-ia |
| Greek | ethopoeia, aetopeia |
| Latin | moralis confictio |
| English | description of manners |
| Subject and adjuncts | [Topics of invention](../topics-of-invention/topics-of-invention.md): description lists a subject's attributes, which is the work of this topic |
| Exercise | [Impersonation](../progymnasmata/progymnasma-impersonation.md), which practices ethopoeia |
| Related | [Characterismus](characterismus.md), [prosopopoeia](../figures-of-comparison/prosopopoeia.md), [sermocinatio](../figures-of-amplification/sermocinatio.md) |

## When it works and when it misfires
<!-- type: principle -->

Ethopoeia persuades when the portrayed character behaves consistently. A single detail out of character breaks the illusion. It also misfires when the character is given only in adjectives, which leaves each reader to invent the behavior.

In professional writing ethopoeia is the method behind voice guides, user personas and onboarding scripts. Describe what the character does and what it refuses to do, and give a sample or two, so that different writers produce the same person.

## Example: a voice described as a character
<!-- type: example -->

A software company's support style guide used to say "be friendly and helpful." Every writer interpreted it differently. The revision describes a character: "Our support voice is a patient colleague who knows the product well. Never rushed, never chirpy. Willing to say 'I don't know yet. I'll find out by tomorrow.' Explains the why when a customer is frustrated, and skips it when they just want the fix."

Ethopoeia describes tendencies, manners and feelings so others can produce them. The guide adds two sample replies in that voice. New support writers sound consistent within a week, because they are imitating a person they can picture rather than applying adjectives.

## Machine rhetorics: system prompts as ethopoeia
<!-- type: machine-rhetorics -->

A system prompt that describes a persona is a form of ethopoeia, and a model's output reflects how well that description was written. "Friendly and helpful" produces the default assistant voice. Specific habits and limits, like the ones above, produce a recognizable character.

**Claim:** A system prompt that describes a persona is a form of ethopoeia, and a model's output reflects how well that description was written.

**Grounds:** Models adopt the manners described to them. Vague persona descriptions produce the default voice, while specific habits and limits produce a recognizable character.

The block below applies ethopoeia inside a larger prompt that already states the task.

```markdown
## Principle: ethopoeia
Write in the voice of the character described in the Reference
section.
- Follow its habits and limits exactly.
- Match the sample replies in length and tone.

## Reference: character
[Describe the character's habits, limits and what it never does, with two sample replies.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "ethopoeia," rhetoric.byu.edu. CC BY 3.0.
- Aquila Romanus 4 ("ethopoeia," "moralis confictio"); Isidore 2.14.1-2; Sherry (1550) 67 ("aetopeia") (cited by Silva).
