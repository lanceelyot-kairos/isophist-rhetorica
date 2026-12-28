---
id: coenotes
title: Coenotes
kind: term
in_set: "[[figures-of-repetition]]"
names:
  greek: [coenotes]
  latin: []
  english: [combined repetition]
description: "The repetition of one phrase at the beginning and another at the end of successive paragraphs or passages."
answers_question: "What is coenotes, and how does it differ from symploce?"
groups: [clause]
part_of: ["[[figures-of-repetition]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: ["[[anaphora]]", "[[epistrophe]]"]
related: ["[[symploce]]", "[[anaphora]]", "[[epistrophe]]"]
domain: stable
status: draft
sources:
  - Bullinger, Figures of Speech Used in the Bible (1898) 345
silva_url: https://rhetoric.byu.edu/Figures/C/coenotes.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [coenotes, symploce, framing, boilerplate]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Coenotes

## What coenotes is
<!-- type: concept -->

Coenotes comes from the Greek for "sharing in common." Its English name is combined repetition.

It frames successive paragraphs or passages with two repeated phrases: one at the start of each and another at the end.

It is a more specific kind of [symploce](symploce.md): symploce repeats words around clauses, while coenotes repeats whole phrases around larger units. Its best-known instances are liturgical, such as psalms with a repeated refrain.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | cee'-no-tees |
| Greek | coenotes |
| Latin | None recorded |
| English | combined repetition |
| Group | Repetition of clauses and phrases |
| Related figures | [Symploce](symploce.md), [anaphora](anaphora.md), [epistrophe](epistrophe.md) |

## When it works and when it misfires
<!-- type: principle -->

Coenotes suits writing meant to be recited or heard many times, where a refrain is a comfort, not a delay. In documents read once for information, repeated framing phrases are padding. The frame also misfires when it stays fixed while the content between it grows stale, because readers learn to skip the whole block.

In workplace writing a stable frame helps a recurring document such as a weekly update, a standup note or a shift handover. Readers know where each part starts and ends, so they can jump to what changed. For a one-time report, drop the frame and let the headings do that work.

## Example: a frame that makes a ritual
<!-- type: example -->

A team's weekly release note opens every section with "This week we shipped" and closes every section with "Thanks to everyone who tested." Readers know where each section starts and ends, and testers see their thanks every week.

Coenotes frames successive passages with two repeated phrases. For a familiar weekly ritual it works: the frame tells readers the note's structure at a glance, and the closing thanks has become something the testers look for. If the same frame appeared in a one-off report, it would feel like boilerplate.

## Machine rhetorics: framing boilerplate
<!-- type: machine-rhetorics -->

Generated reports often contain accidental coenotes: each section opens and closes with the same stock phrase ("In this section..." and "Overall, this shows..."). A deliberate frame serves a recurring reader. An accidental one is padding.

**Claim:** Generated reports often contain accidental coenotes: each section opens and closes with the same stock phrase.

**Grounds:** Stock section openers and closers are common in generated long-form text.

The block below applies coenotes inside a larger prompt that already states the task.

```markdown
## Principle: coenotes
Use the opening and closing phrases in the Reference section for every
section, and no other stock phrases.
- Keep the frame identical each time.
- Put the substance between the frames.

## Reference: frame
[Give the opening and closing phrases.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "coenotes," rhetoric.byu.edu. CC BY 3.0.
- Bullinger (1898) 345 (cited by Silva). Silva's example is Psalm 136:1-3.
