---
id: auxesis
title: Auxesis
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: [auxesis]
  latin: [incrementum]
  english: [the avancer, amplification]
description: "Arranging words or clauses in increasing force; or naming something in terms disproportionately large."
answers_question: "What is auxesis, and how does it differ from climax and hyperbole?"
part_of: ["[[figures-of-amplification]]", "[[figures-of-definition]]"]
precedes: []
follows: []
opposes: ["[[meiosis]]"]
prepares_for: []
employs: []
related: ["[[climax]]", "[[hyperbole]]", "[[meiosis]]", "[[amplification]]"]
domain: stable
status: draft
sources:
  - Quintilian 8.4.3 (incrementum)
  - Melanchthon, Elementorum Rhetorices D4r
  - Peacham (1577) N4r
  - Puttenham (1589) 226
  - Day (1599) 91
silva_url: https://rhetoric.byu.edu/Figures/A/auxesis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [auxesis, incrementum, amplification, exaggeration]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Auxesis

## What auxesis is
<!-- type: concept -->

Auxesis comes from the Greek for "increase." Its Latin name is *incrementum*, and in English it has been called the avancer or amplification.

It has three senses in Silva. It arranges words or clauses in order of increasing force, close to [climax](climax.md). It refers to something in terms disproportionately large, a kind of [hyperbole](hyperbole.md), as when someone says of a scratch, "Look at this wound!" And it can name [amplification](../general-strategies/amplification.md) in general.

In the second sense it is the opposite of [meiosis](../figures-of-definition/meiosis.md), and Silva files it with the [figures of definition](../figures-of-definition/figures-of-definition.md) as well, since naming something larger is a way of redefining it.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ok-see'-sis |
| Greek | auxesis |
| Latin | incrementum |
| English | the avancer, amplification |
| Related | [Climax](climax.md), [hyperbole](hyperbole.md), [meiosis](../figures-of-definition/meiosis.md) |

## When it works and when it misfires
<!-- type: principle -->

Rising force persuades when each step really is stronger than the last. The reader feels the build. Inflated naming persuades only when the audience already feels the thing is large. Otherwise it reads as alarm or as a joke.

In an escalation email or a risk summary, order the consequences so each one is a checkable step up from the last, and end on the one with a fixed date or cost. Let the facts carry the size instead of adjectives such as "critical."

## Example: an escalation that climbs
<!-- type: example -->

A finance analyst emails the engineering lead about a reporting bug that has been sitting in the queue for two weeks: "The bug first delayed one regional report. Last week it blocked the monthly close. Today it is holding up the external audit, which has a filing deadline of April 15."

Each clause raises the stakes over the one before, so the reader feels the problem growing while learning its history. The order matters. Lead with the audit and the earlier effects look trivial. Mention them in random order and the escalation is lost.

This is auxesis in its first sense, ordering by increasing force. The email gets the bug moved to the top of the queue the same afternoon, because the last clause names a date nobody can move.

## Machine rhetorics: inflation by default
<!-- type: machine-rhetorics -->

Asked to "write an email escalating this bug," a model describes it as "a critical issue severely impacting our operations." That is auxesis in its second sense, naming the thing in inflated terms. The first sense, ordering real consequences by force, has to be asked for, and it persuades better because each step can be checked.

**Claim:** Generated prose tends toward auxesis in its second sense, naming ordinary things in inflated terms ("a game-changing update").

**Grounds:** Promotional language is common in the text that shapes these models. The first sense, ordering by real force, is the one worth asking for.

The block below applies auxesis inside a larger prompt that already states the task.

```markdown
## Principle: auxesis
Order the consequences in the Reference section from least to most
serious.
- Give each consequence its own clause, with a specific fact.
- End on the consequence with a fixed date or cost.
- Use no intensifying adjectives such as "critical" or "severe."

## Reference: consequences
[List each consequence with its fact, in any order.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "auxesis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 8.4.3 ("incrementum"); Melanchthon, *Elementorum Rhetorices* D4r; Peacham (1577) N4r; Puttenham (1589) 226 ("the avancer"); Day (1599) 91 (cited by Silva).
