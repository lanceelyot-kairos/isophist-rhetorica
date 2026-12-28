---
id: ekphrasis
title: Ekphrasis
kind: term
in_set: "[[figures-of-description]]"
names:
  greek: [ekphrasis, ecphrasis]
  latin: [evidentia]
  english: [description, description of a work of art]
description: "Vivid description that places a subject before the audience's eyes; later, the literary description of a work of art."
answers_question: "What is ekphrasis, and how does its narrow modern sense differ from the classical one?"
part_of: ["[[figures-of-description]]", "[[enargia]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[enargia]]", "[[progymnasma-description]]", "[[topographia]]", "[[pragmatographia]]", "[[progymnasmata]]"]
domain: stable
status: draft
sources:
  - Aphthonius 12
  - Nicolaus 491-93
silva_url: https://rhetoric.byu.edu/Figures/E/ecphrasis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [ekphrasis, ecphrasis, description, art writing]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Ekphrasis

## What ekphrasis is
<!-- type: concept -->

Ekphrasis comes from the Greek for "to speak out." It is also spelled ecphrasis, and its Latin name is *evidentia*.

It has three senses. It is vivid description that places an object, person or event before the listener's eyes, much like [enargia](enargia.md). It is the Greek name of the [progymnasmata](../progymnasmata/progymnasmata.md) exercise in description ([description](../progymnasmata/progymnasma-description.md)). And in a narrower sense, fixed by Philostratus in the second century, it is the literary description of a work of art.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ek'-fra-sis |
| Greek | ekphrasis, ecphrasis |
| Latin | evidentia |
| English | description, description of a work of art |
| Related | [Enargia](enargia.md), [description](../progymnasmata/progymnasma-description.md), [topographia](topographia.md), [pragmatographia](pragmatographia.md) |

> [!note] For Lance
> The id uses the spelling ekphrasis, which the progymnasmata entries already linked to. Silva spells it ecphrasis. Both spellings are listed under Greek names.

## When it works and when it misfires
<!-- type: principle -->

In its narrow sense, ekphrasis has to do two things at once: describe the work and say what it means. A description that only lists what is in the painting leaves out why anyone should look. One that only interprets loses the reader who has not seen it. When it holds both, a reader who never sees the work can still follow what is said about it.

Workplace ekphrasis is most often alt text, a caption or a figure description in a report. The same balance applies there: say what the image shows, then what the reader should take from it.

## Example: alt text as everyday ekphrasis
<!-- type: example -->

A product team publishes a blog post with a chart of weekly sign-ups. The default alt text says "Chart." A writer replaces it with ekphrasis, a word picture of a visual work for someone who cannot see it: "Line chart of weekly sign-ups from January to June. Sign-ups hold near 200 a week until the April redesign, then climb to about 450 and stay there through June."

The description does not list every axis label and gridline. It gives the kind of image, the range and the one point the chart makes, which is the point the post is arguing. A screen reader user gets the same argument a sighted reader gets from a glance.

## Machine rhetorics: listing instead of meaning
<!-- type: machine-rhetorics -->

Image-description models produce ekphrasis in the narrow sense, and their weakness is the one the handbooks warned about: listing contents without saying what matters. Generated alt text often names every element in a chart. Asking for the one point the image makes, then the details that support it, matches the older advice.

**Claim:** Image-description models list contents without saying what matters.

**Grounds:** Generated alt text often names every object in an image. Asking for the one point the image makes, then the details that support it, matches the older advice.

The block below applies ekphrasis inside a larger prompt that already states the task.

```markdown
## Principle: ekphrasis
Describe the image for a reader who cannot see it, leading with the
point it makes.
- Name the kind of image in a few words.
- State the one point it makes in the surrounding text.
- Give only the details that support that point.

## Reference: image and context
[Describe the image and paste the paragraph it appears in.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "ecphrasis," rhetoric.byu.edu. CC BY 3.0.
- Aphthonius 12; Nicolaus 491-93 (cited by Silva). Philostratus, *Imagines*, for the narrower sense (named by Silva).
