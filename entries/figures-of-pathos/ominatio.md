---
id: ominatio
title: Ominatio
kind: term
in_set: "[[figures-of-pathos]]"
names:
  greek: []
  latin: [ominatio]
  english: [foreboding, prophecy of evil]
description: "A prophecy of evil."
answers_question: "What is ominatio?"
part_of: ["[[figures-of-pathos]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[cataplexis]]", "[[apagoresis]]"]
domain: stable
status: draft
sources:
  - Peacham (1577) L1r
silva_url: https://rhetoric.byu.edu/Figures/O/ominatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [ominatio, prophecy, foreboding, warning]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Ominatio

## What ominatio is
<!-- type: concept -->

Ominatio is Latin for "foreboding." In English it is foreboding or prophecy of evil.

It prophesies evil. Silva's example is the Fool's prophecy in *King Lear*: when priests are more word than matter, and brewers water their malt, then Albion will come to confusion. Where [cataplexis](cataplexis.md) threatens payback for a deed, ominatio forecasts ruin more generally.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | o-mi-na'-ti-o |
| Greek | None recorded |
| Latin | ominatio |
| English | foreboding, prophecy of evil |
| Related | [Cataplexis](cataplexis.md), [apagoresis](apagoresis.md) |

> [!note] For Lance
> Ominatio keeps its Latin name. Silva gives no Greek equivalent.

## When it works and when it misfires
<!-- type: principle -->

Predictions of disaster draw attention, and attention is their only certain effect. They persuade when grounded in a visible trend. Otherwise they read as alarmism. Forecasts that never come true also teach readers to ignore the next one.

In workplace writing, ominatio belongs in risk registers and incident reviews, tied to a specific trend and a specific fix. A forecast that names what will fail, and what would prevent it, gets scheduled. A general warning about risk gets filed away.

## Example: a forecast grounded in how things fail
<!-- type: example -->

A site reliability engineer writes a risk register entry: "If the certificate renewal stays manual, sooner or later someone will be on vacation the week it expires, and the site will go down." The forecast is grounded in how things usually fail: through ordinary absence, not dramatic error.

Ominatio prophesies evil. The entry works because the prophecy is specific and plausible. Everyone knows people take vacations, and everyone knows certificates expire.

The fix, automating the renewal, takes two days and is scheduled for the next sprint. A vaguer warning, "manual processes create risk," would have joined the rest of the backlog.

## Machine rhetorics: doom framing
<!-- type: machine-rhetorics -->

Generated commentary on technology often defaults to ominatio: "This could fundamentally reshape everything." Dramatic forecasts are common in the text that shapes these models. A useful forecast names the specific failure and how it would happen.

**Claim:** Generated commentary on technology often defaults to ominatio.

**Grounds:** Dramatic forecasts are common in the text that shapes these models, and they rarely name a mechanism.

The block below applies ominatio inside a larger prompt that already states the task.

```markdown
## Principle: ominatio
Forecast the harm in the Reference section by naming the specific way
it would happen.
- Describe the ordinary circumstances that would cause it.
- Name the fix.
- Use no dramatic language.

## Reference: risk
[Describe the risk and the circumstances that would trigger it.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "ominatio," rhetoric.byu.edu. CC BY 3.0.
- Peacham (1577) L1r (cited by Silva). Shakespeare, *King Lear* 3.2, quoted as Silva's example.
