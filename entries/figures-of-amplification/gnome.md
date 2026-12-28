---
id: gnome
title: Gnome
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: [gnome]
  latin: [sententia]
  english: [director, maxim, saying]
description: "A short, pithy saying."
answers_question: "What is a gnome, and how does it relate to maxims, proverbs and sententiae?"
part_of: ["[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[maxim]]", "[[sententia]]", "[[progymnasma-proverb]]", "[[progymnasma-chreia]]", "[[apothegm]]", "[[paroemia]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) U3r
  - Puttenham (1589) 243
silva_url: https://rhetoric.byu.edu/Figures/G/gnome.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [gnome, maxim, proverb, saying, aphorism]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Gnome

## What gnome is
<!-- type: concept -->

Gnome comes from the Greek for "to know." Puttenham called it "the director," since a saying directs conduct.

It is one of several terms for a short, pithy saying, along with adage, [apothegm](../figures-of-place/apothegm.md), [maxim](../figures-of-place/maxim.md), [paroemia](../figures-of-place/paroemia.md), proverb and [sententia](../figures-of-place/sententia.md). "A stitch in time saves nine." It connects to the [progymnasmata](../progymnasmata/progymnasmata.md) exercises on the [chreia](../progymnasmata/progymnasma-chreia.md) and the [proverb](../progymnasmata/progymnasma-proverb.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | nome |
| Greek | gnome |
| Latin | sententia |
| English | director, maxim, saying |
| Topic of invention | Testimony: maxims and proverbs, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Maxim](../figures-of-place/maxim.md), [sententia](../figures-of-place/sententia.md), [proverb](../progymnasmata/progymnasma-proverb.md), [chreia](../progymnasmata/progymnasma-chreia.md) |

## When it works and when it misfires
<!-- type: principle -->

A saying borrows the authority of common wisdom, which is why it amplifies: it suggests the point is not the writer's alone. It persuades when the saying fits exactly and the audience shares it. A forced proverb sounds like filler. A saying also wears thin when it is so familiar that readers skim it, or when it is misattributed and someone notices.

At a project kickoff or in a policy memo, a saying can make a costly rule sound like common sense. Choose one that fits the case exactly, or draw on the team's own lore, such as an incident everyone remembers.

## Example: a saying that frames a policy
<!-- type: example -->

A data engineering lead opens the kickoff for a database migration: "Measure twice, cut once. Before we migrate anything, we run the full migration against a test copy and compare every table." The saying frames a time-consuming policy as common sense, and the team accepts a week of rehearsal it might otherwise have resisted.

The gnome works because it is familiar to this audience and directly applicable: migration is a cut that cannot be undone. A saying chosen for its ring rather than its fit would have sounded like decoration. The lead could have drawn on the team's own lore just as well, such as the outage two years ago that everyone remembers, which acts as a local proverb.

## Machine rhetorics: stock aphorisms
<!-- type: machine-rhetorics -->

Generated text draws on a small set of overused sayings and quotes, often misattributed. Asked for "an inspiring opener," a model reaches for the same few. A gnome works best drawn from the audience's own field, history or culture, which the writer knows better than the model.

**Claim:** Generated text draws on a small set of overused sayings and quotes.

**Grounds:** Frequent sayings are frequent in training data. A gnome works best drawn from the audience's own field or culture, which the writer knows better than the model.

The block below applies gnome inside a larger prompt that already states the task.

```markdown
## Principle: gnome
Use one short saying only if it comes from the Reference section and
applies directly to the action proposed.
- Follow the saying at once with the concrete policy it frames.
- Do not attribute a saying to a person unless the Reference section
  does.

## Reference: sayings
[List sayings, proverbs or team lore familiar to this audience.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "gnome," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) U3r; Puttenham (1589) 243 ("director") (cited by Silva).
