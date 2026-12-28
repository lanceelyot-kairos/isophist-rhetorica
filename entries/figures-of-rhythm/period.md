---
id: period
title: Period
kind: term
in_set: "[[figures-of-rhythm]]"
names:
  greek: [periodos, hirmos]
  latin: [ambitus, circumductum, continuatio, conclusio]
  english: [periodic sentence, long loose]
description: "A sentence that suspends the completion of its sense until the end."
answers_question: "What is a period, and why suspend a sentence's meaning?"
part_of: ["[[figures-of-rhythm]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[membrum]]", "[[articulus]]", "[[hyperbaton]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.9
  - Cicero, Orator 204-226
  - Quintilian 9.4.122-130
  - Puttenham (1589)
silva_url: https://rhetoric.byu.edu/Figures/P/period.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [period, periodic sentence, suspension, rhythm]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Period

## What period is
<!-- type: concept -->

Period comes from the Greek *periodos*, "going around, course." Its other Greek name is *hirmos*, and its Latin names are *ambitus*, *circumductum*, *continuatio* and *conclusio*. In English it is the periodic sentence.

A period is a sentence that holds back the completion of its sense until the end. Silva notes that the form suits Greek and Latin, which favor the verb at the end, and that English can only approximate it. Silva's example is the opening of *Paradise Lost*, where the main verb, "Sing," arrives only in the sixth line.

The period is built from [membrum](membrum.md) and [articulus](articulus.md). Aristotle contrasts the periodic style with the loose, running style.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | periodos, hirmos |
| Latin | ambitus, circumductum, continuatio, conclusio |
| English | periodic sentence, long loose |
| Related | [Membrum](membrum.md), [articulus](articulus.md), [hyperbaton](../figures-of-order/hyperbaton.md) |

## When it works and when it misfires
<!-- type: principle -->

Suspension holds attention, since the reader cannot rest until the sense completes. A period gives weight to its final words, and it taxes readers who need the main point early. It misfires when the suspended clauses run so long that the reader forgets what they are waiting for.

In professional writing the period belongs in a speech, a keynote or a closing line, where the final words should land hardest. Reports and instructions usually do better with loose sentences that state the main point first.

## Example: a sentence that holds its point to the end
<!-- type: example -->

A keynote speaker tells the story of a documentation team's turnaround in one periodic sentence: "When the documentation was out of date, when the support queue was three weeks deep, and when every release broke something no one had tested, one writer started a checklist." The sense is held back until the final clause.

The period builds suspense through its subordinate clauses and lands its point last, where it has the most force. Spoken aloud, it lets the audience feel the weight of the problems before hearing the small act that changed things. In a written report, the same content would be clearer in loose sentences, with the action first.

## Machine rhetorics: loose sentences by default
<!-- type: machine-rhetorics -->

Plain-language guidance and model defaults both favor loose sentences, so periodic sentences are rare in generated prose. A writer who wants one, for a speech or a closing line, has to ask for it and should use it once.

**Claim:** Plain-language guidance and model defaults both favor loose sentences, so periodic sentences are rare in generated prose.

**Grounds:** Loose sentences put the main clause first, which suits most professional writing.

The block below applies period inside a larger prompt that already states the task.

```markdown
## Principle: period
Write one periodic sentence for the key moment, holding the main
clause until the end.
- Build the subordinate clauses from the facts in the Reference
  section.
- Use loose sentences everywhere else.

## Reference: situation and point
[Describe the situation and the point to land.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "period," rhetoric.byu.edu. CC BY 3.0.
- Silva gives the definition and the *Paradise Lost* example; Aristotle, *Rhetoric* 3.9; Cicero, *Orator* 204-226; Quintilian 9.4.122-130 discuss periodic style.
