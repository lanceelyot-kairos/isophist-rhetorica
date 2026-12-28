---
id: ellipsis
title: Ellipsis
kind: term
in_set: "[[figures-of-omission]]"
names:
  greek: [ellipsis, eclipsis]
  latin: [defectus]
  english: [figure of default]
description: "Leaving out a word or short phrase that context makes clear."
answers_question: "What is ellipsis as a figure, and when does leaving words out help?"
part_of: ["[[figures-of-omission]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[zeugma]]", "[[syllepsis]]", "[[prozeugma]]", "[[anapodoton]]", "[[asyndeton]]"]
domain: stable
status: draft
sources:
  - Quintilian 9.3.58, 8.6.21
  - Susenbrotus (1540) 25
  - Sherry (1550) 31
  - Peacham (1577) E3v
  - Puttenham (1589) 175
  - Day (1599) 81
silva_url: https://rhetoric.byu.edu/Figures/E/ellipsis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [ellipsis, omission, implied words, concision]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Ellipsis

## What ellipsis is
<!-- type: concept -->

Ellipsis comes from the Greek for "falling short." It is also called eclipsis in Greek and *defectus* in Latin, and Puttenham called it the "figure of default."

It omits a word or short phrase that context makes clear. Silva's examples: "The average person thinks he isn't," where "average" is understood at the end, and "John forgives Mary and Mary, John," where the comma marks the missing verb. It underlies the [zeugma](../figures-of-division/zeugma.md) figures.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | el-lip'-sis |
| Greek | ellipsis, eclipsis |
| Latin | defectus |
| English | figure of default |
| Related | [Zeugma](../figures-of-division/zeugma.md), [syllepsis](../figures-of-division/syllepsis.md), [prozeugma](../figures-of-division/prozeugma.md), [anapodoton](../figures-of-grammar/anapodoton.md), [asyndeton](asyndeton.md) |

> [!note] For Lance
> The figure is not the punctuation mark (...), though the mark takes its name from it.

## When it works and when it misfires
<!-- type: principle -->

Ellipsis lets the reader supply what is obvious, which makes the sentence shorter and often sharper. It fails when the reader supplies the wrong word. The more readers a text has, the more likely it is that one of them fills the gap differently.

That failure is a common source of ambiguity in requirements. Keep ellipsis for headlines and slide titles, and write requirements and instructions in full sentences with their verbs.

## Example: an omission that clarifies and one that confuses
<!-- type: example -->

A quarterly review slide is titled: "Revenue up, costs down." The verbs are omitted, and the title reads instantly. The same team's product requirements document says: "The user can export reports and the admin, settings." The omitted verb could be "export" or "manage," and two engineers build different things.

Ellipsis omits what context makes clear. On a slide, context does make it clear, and the omission speeds reading. In a requirements document, context is not enough, and the omission creates ambiguity that costs a sprint.

The fix is simple: "The admin can manage settings." The same figure is a virtue in a headline and a defect in a specification.

## Machine rhetorics: fragments in headings and bullets
<!-- type: machine-rhetorics -->

Models rarely use ellipsis in prose but use it heavily in headings and bullet fragments. Generated bullets often read as telegraphic notes that leave out the verb, so the reader has to guess what happens. In requirements and instructions, every omission should be checked.

**Claim:** Models rarely use ellipsis in prose but use it heavily in headings and bullet fragments.

**Grounds:** Generated bullets often read as telegraphic notes, omitting verbs a reader needs.

The block below applies ellipsis inside a larger prompt that already states the task.

```markdown
## Principle: ellipsis
Omit words only where the context makes the meaning unmistakable.
- In requirements and instructions, write full sentences with verbs.
- In headings and slide titles, omission is allowed if the meaning
  stays clear.

## Reference: document type
[State what kind of document this is and who will act on it.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "ellipsis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 9.3.58, 8.6.21 ("eclipsis"); Susenbrotus (1540) 25; Sherry (1550) 31 ("eclipsis," "defectus"); Peacham (1577) E3v; Puttenham (1589) 175 ("figure of default"); Day (1599) 81 (cited by Silva).
