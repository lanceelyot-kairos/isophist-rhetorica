---
id: ara
title: Ara
kind: term
in_set: "[[figures-of-pathos]]"
names:
  greek: [ara, areia]
  latin: [execratio]
  english: [execration, the curse]
description: "Cursing or expressing detestation of a person or thing, for the evils they bring or for evil in their nature."
answers_question: "What is ara, and when does a curse persuade?"
part_of: ["[[figures-of-pathos]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[deprecatio]]", "[[cataplexis]]", "[[ominatio]]", "[[paraenesis]]", "[[bdelygmia]]"]
domain: stable
status: draft
sources:
  - Melanchthon, Institutiones Rhetoricae
  - Sherry (1550)
silva_url: https://rhetoric.byu.edu/Figures/A/ara.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [ara, curse, execration, imprecation]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Ara

## What ara is
<!-- type: concept -->

Ara is Greek for "a prayer for evil, a curse." Its other Greek name is *areia*, its Latin name is *execratio*, and in English it is execration or the curse.

It is cursing a person or thing, or expressing detestation of them, because of the harm they cause or the evil they embody. Melanchthon treats it as a kind of exclamation. Silva relates it to [deprecatio](deprecatio.md), which prays against an evil, and to the threatening figures [cataplexis](cataplexis.md) and [ominatio](ominatio.md). Silva also points to the [commonplace](../progymnasmata/progymnasma-commonplace.md) and [comparison](../progymnasmata/progymnasma-comparison.md) exercises in the [progymnasmata](../progymnasmata/progymnasmata.md), where amplifying a vice against a wrongdoer is the core move.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | a'-ra |
| Greek | ara, areia |
| Latin | execratio |
| English | execration, the curse |
| Related | [Deprecatio](deprecatio.md), [cataplexis](cataplexis.md), [ominatio](ominatio.md), [paraenesis](paraenesis.md), [bdelygmia](bdelygmia.md) |

## When it works and when it misfires
<!-- type: principle -->

A curse states the speaker's moral verdict at full intensity. It rallies an audience that already shares the verdict and alienates one that does not, so it belongs late in a speech, after the case for the verdict has been made. Aimed at a person instead of a practice, it turns a shared complaint into a grudge.

At work, ara survives mostly as informal exaggeration about a process or a tool, said among people who all suffered from it. Keep it away from anyone's name and out of documents that leave the team.

## Example: a curse on a practice
<!-- type: example -->

After a postmortem in which a silent deploy failure cost a weekend, an engineer says in the hallway: "A plague on every deploy script that fails silently." Nobody is being asked to agree. The line names the evil so plainly that it becomes the team's shorthand for the fix.

Ara curses a person or thing for the harm it causes. Aimed at a practice rather than a person, it can be a healthy outlet and a memorable summary of a lesson. The team adds "no silent failures" to its deployment checklist the next week, and "a plague on it" becomes the phrase they use when they find another one.

## Machine rhetorics: softened imprecation
<!-- type: machine-rhetorics -->

Models soften or refuse curses, so generated text rarely carries ara's force. Safety tuning pushes outputs away from imprecation, which is right when the target is a person. A writer who wants ara aimed at a practice may need to write the line personally.

**Claim:** Models soften or refuse curses, so generated text rarely carries ara's force.

**Grounds:** Safety tuning pushes outputs away from imprecation, even when the target is a practice rather than a person.

The block below applies ara inside a larger prompt that already states the task.

```markdown
## Principle: ara
Name the harmful practice in the Reference section plainly, as the
thing to eliminate, and state the fix.
- Aim the language at the practice, never at a person.
- Follow with the specific fix.

## Reference: practice and harm
[Describe the practice and the harm it caused.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "ara," rhetoric.byu.edu. CC BY 3.0.
- Melanchthon, *Institutiones Rhetoricae*; Sherry (1550) ("execracio"); Peacham ("execracion") (cited by Silva).
