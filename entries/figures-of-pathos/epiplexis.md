---
id: epiplexis
title: Epiplexis
kind: term
in_set: "[[figures-of-pathos]]"
names:
  greek: [epiplexis]
  latin: [increpatio]
  english: [rebuke]
description: "Asking questions to chide, to express grief, or to inveigh."
answers_question: "What is epiplexis, and how does it differ from other rhetorical questions?"
part_of: ["[[figures-of-pathos]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[erotema]]", "[[exuscitatio]]", "[[inter-se-pugnantia]]"]
domain: stable
status: draft
sources:
  - Sherry (1550) 51
silva_url: https://rhetoric.byu.edu/Figures/E/epiplexis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [epiplexis, rhetorical question, rebuke, lament]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Epiplexis

## What epiplexis is
<!-- type: concept -->

Epiplexis comes from the Greek for "to strike upon." Its Latin name is *increpatio*, and in English it is rebuke.

It asks questions in order to chide, to grieve or to inveigh. It is a kind of rhetorical question ([erotema](../figures-of-refutation/erotema.md)) whose purpose is reproach or lament rather than inquiry. Silva's example is Job's "Why died I not from the womb?"

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | e-pi-plex'-is |
| Greek | epiplexis |
| Latin | increpatio |
| English | rebuke |
| Related | [Erotema](../figures-of-refutation/erotema.md), [exuscitatio](exuscitatio.md), [inter se pugnantia](inter-se-pugnantia.md) |

## When it works and when it misfires
<!-- type: principle -->

A reproachful question makes the listener supply the answer, and the answer convicts them. That makes epiplexis sharper than a statement, and harder to receive gracefully. When the listener cannot answer without losing face, the question hardens them instead of moving them.

In workplace writing, a reproachful question in a review comment or an email usually costs more trust than it gains. State the problem and the fix instead, and keep the question for a letter of protest where the edge is the point.

## Example: a question that rebukes
<!-- type: example -->

A code review comment reads: "Did anyone run the tests before merging this?" The question is a rebuke, and the author knows it. Epiplexis asks in order to chide, not to learn.

The comment gets the tests fixed and costs some trust. A teammate suggests the plain statement instead: "The tests fail on this branch. Let's fix them before merging. The failing test is in billing_spec, line 42." The statement gives the same information, plus the location, without the edge.

Epiplexis has its place, in a speech or a letter of protest, but in a code review it reads as contempt.

## Machine rhetorics: flagging rebuking questions
<!-- type: machine-rhetorics -->

Epiplexis is useful to recognize in review. A model can flag rebuking questions in a draft so the writer can decide whether the edge is intended. That is often more useful than generating the figure.

**Claim:** Epiplexis is useful to recognize in review: a model can flag rebuking questions in a draft so the writer can decide whether the edge is intended.

**Grounds:** Rebuking questions are easy to write in frustration and easy to miss on rereading.

The block below applies epiplexis inside a larger prompt that already states the task.

```markdown
## Principle: epiplexis
Find any question in the draft that rebukes rather than asks.
- Quote each one.
- Offer a plain statement that gives the same information.

## Reference: draft
[Paste the review comments or message.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "epiplexis," rhetoric.byu.edu. CC BY 3.0.
- Sherry (1550) 51 ("epiplexis," "increpacio") (cited by Silva).
