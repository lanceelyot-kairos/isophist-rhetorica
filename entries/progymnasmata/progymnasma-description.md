---
id: progymnasma-description
title: Description
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [ekphrasis]
  latin: [descriptio]
  english: [description]
description: The twelfth progymnasma, in which a student describes a person, place, action or thing so vividly that it seems to stand before the audience's eyes.
answers_question: What made a description successful in the progymnasmata, and how was it ordered?
position: 12
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-thesis]]"]
follows: ["[[progymnasma-impersonation]]"]
opposes: []
prepares_for: ["[[narratio]]"]
employs: ["[[enargia]]", "[[hypotyposis]]", "[[effictio]]"]
related: ["[[ekphrasis]]", "[[progymnasma-narrative]]"]
domain: stable
status: draft
sources:
  - Aphthonius, Progymnasmata, on description
  - Theon, Progymnasmata, on ekphrasis
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Description.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [description, ekphrasis, enargia, vividness, alt text]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Description

## What the description exercise is
<!-- type: concept -->

Description is [*ekphrasis*](../figures-of-description/ekphrasis.md) in Greek and *descriptio* in Priscian's Latin.

It is writing that brings its subject "clearly before the eyes." The subjects were the same as for the [encomium](progymnasma-encomium.md): people, actions, times, places, animals and plants. The goal was vividness, so that a listener seems to see the thing.

Later the word ekphrasis narrowed to mean the description of a work of art. In the progymnasmata it covers any subject. A complete description followed a natural order: a person from head to foot, an action from its start to its results.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | ekphrasis |
| Latin | descriptio (Priscian) |
| Set and position | [Progymnasmata](progymnasmata.md), 12 of 14 |
| Previous and next | [Impersonation](progymnasma-impersonation.md), [thesis](progymnasma-thesis.md) |
| Subjects | persons, actions, times, places, animals, plants |
| Order | person: head to foot; action: start to results |
| Classical example | the acropolis of Alexandria (Aphthonius) |
| Related figures | [Enargia](../figures-of-description/enargia.md), [hypotyposis](../figures-of-description/hypotyposis.md), [effictio](../figures-of-description/effictio.md) |

## How to write a description
<!-- type: task -->

1. Choose the subject and the order that fits it: spatial for a person or place, temporal for an action.
2. Move through the subject in that order without skipping back.
3. Use concrete, sensory detail.
4. Draw on figures of vividness where they help the reader see.
5. Stop when the picture is complete.

## When it works and when it misfires
<!-- type: principle -->

Description works when the order is one the reader can follow. A reader building a picture needs to know where they are in it, so an orderly path does most of the work.

It misfires when vividness becomes the goal in itself. A description serves the argument or narrative around it. One that runs on for its own sake loses the reader the handbooks wanted to hold.

## Example: an alt-text description
<!-- type: example -->

Subject: a chart on a product page.

"Line chart of monthly support tickets from January to December. The line starts near 400 in January, climbs to a peak of about 900 in May, the month of the redesign, then falls steadily to about 300 by December, below where it began."

The description moves in the order the chart is read, left to right, and ends on the result that matters.

## Machine rhetorics: alt text as working ekphrasis
<!-- type: machine-rhetorics -->

An image-description tool writes alt text for a product chart: "A line chart with blue and orange lines, x-axis labeled with months, y-axis labeled with numbers, and a legend in the top right." Every element is named and the chart's point is missing. Asked to describe the chart in natural order, starting with what it shows and ending with the single trend that matters, the tool produces alt text a screen reader user can act on.

**Claim:** Alt text is a working form of ekphrasis, and the exercise's two rules, natural order and a complete picture, are good tests for machine-generated image descriptions.

**Grounds:** Accessibility guidance asks image descriptions to convey what the image shows and why it is there. Generated descriptions often list objects without an order or miss the point of the image, as in describing a chart's colors but not its trend.

The block below applies description inside a larger prompt that already states the task.

```markdown
## Principle: description
Describe the image in the Reference section in natural order, so a
reader who cannot see it gets the complete picture.
- Name the kind of image first.
- Describe what it shows from start to finish, in order.
- End with the point the surrounding text needs.

## Reference: image and context
[Describe the image and paste the paragraph it appears in.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: description," rhetoric.byu.edu. CC BY 3.0.
- Aphthonius and Theon, *Progymnasmata*, on description. Translation in Kennedy, *Progymnasmata* (2003).
