---
id: qualities-of-style
title: Qualities of style
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: []
  latin: [genera elocutionis]
  english: [qualities of style, descriptive terms of style]
description: "The large descriptive vocabulary for the general character of a style, such as brevity, clarity, gravity or charm."
answers_question: "What terms has the tradition used to describe the general qualities of a style?"
part_of: ["[[style]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[style]]", "[[virtues-of-style]]", "[[levels-of-style]]", "[[figures-of-vice]]", "[[copia]]", "[[enargia]]", "[[decorum]]"]
domain: stable
status: draft
sources:
  - Quintilian 8-9
  - Hermogenes, On Types of Style
  - Burton, Silva Rhetoricae, Qualities of Style
silva_url: https://rhetoric.byu.edu/Canons/Style/Style-Qualities.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [qualities of style, brevitas, gravitas, suavitas, perspicuitas, style types]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Qualities of style

## What the qualities of style are
<!-- type: concept -->

The qualities of style are called *genera elocutionis* in Latin. In English they are also called the descriptive terms of style.

Alongside the [virtues of style](virtues-of-style.md) and the [levels of style](levels-of-style.md), the tradition built a large vocabulary for the general qualities of a style. Many of these terms describe virtues or vices. Others name aspects of a style too diffuse to pin to a single figure. Some overlap with figures of speech or with [general rhetorical strategies](../general-strategies/general-strategies.md) such as [copia](../rhetorical-pedagogy/copia.md).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | genera elocutionis |
| English | qualities of style, descriptive terms of style |
| Qualities usually praised | brevitas (brevity), claritas and perspicuitas (clarity), dignitas, gravitas, energia, evidentia ([enargia](../figures-of-description/enargia.md)), puritas, proprietas, suavitas (sweetness), splendor, urbanitas, venustas (charm), vehementia, plenitudo, numerositas (rhythm), simplicitas |
| Qualities usually faulted | ambitio ([cacozelia](../figures-of-vice/cacozelia.md)), languida, obscuritas, tediosum ([homiologia](../figures-of-repetition/homiologia.md)), tumiditas ([bomphiologia](../figures-of-vice/bomphiologia.md)), negligentia, sicca (dryness), vacui (emptiness) |
| Example definition | Aequabile: a flexible, subtle, succinct style that uses figures sparingly, marked by fullness and ease |
| Related | [Style](style.md), [virtues of style](virtues-of-style.md), [levels of style](levels-of-style.md), [stylistic vices](../figures-of-vice/figures-of-vice.md), [copia](../rhetorical-pedagogy/copia.md), [enargia](../figures-of-description/enargia.md) |

## Using the vocabulary
<!-- type: principle -->

Each term names one quality, so it gives a writer a target that a broad adjective like "professional" does not. The same quality can be a virtue in one setting and a vice in another, so the terms need [decorum](../encompassing-terms/decorum.md) to apply them.

These terms are most useful as a shared language for feedback. "This section lacks gravitas" or "the brevity here costs clarity" names a quality the writer can work toward.

## Example: style feedback with precise terms
<!-- type: example -->

A reviewer is asked to comment on a draft data-retention policy. Comments like "tighten this up" and "make it more professional" have not helped the writer in past rounds, so the reviewer uses the quality terms instead.

"The overview has good brevitas: three sentences, and a reader knows what changes. The rationale section turns sicca. It lists legal requirements with no case, so one concrete example would give it evidentia, say what happened when a customer asked for deleted records. The closing paragraph has some tumiditas: 'our unwavering commitment to the sanctity of your data' can go." The writer revises in one pass, because each note names a target and says whether it is to be kept, added or cut.

## Machine rhetorics: quality terms as style controls
<!-- type: machine-rhetorics -->

A writer asks a model to "make this policy better." The revision adds adjectives and a warmer tone, which is the model's default notion of better. The writer tries again: "Keep the brevity of the overview. Add evidentia to the rationale with one concrete case. Remove the tumiditas in the closing paragraph." The second revision changes what was asked and leaves the rest.

**Claim:** Precise style-quality terms give writers finer control over generated prose than broad adjectives do.

**Grounds:** Asking for "brevity without losing the conditions" or "gravity, no ornament" describes a target a model can approximate, while "make it better" or "more professional" leaves the model to its defaults.

**Qualifier:** Gloss the Latin term in plain words in the prompt. A model may not apply it the way the tradition does.

The block below applies qualities of style inside a larger prompt that already states the task.

```markdown
## Principle: qualities of style
Revise for the named style qualities only. Change nothing else.
- For each quality in the Reference section, say whether to keep, add
  or cut it, and where.
- Gloss each quality in plain words as you apply it.
- Report each change in one line after the revision.

## Reference: qualities to target
[List each quality, its plain gloss and the section it applies to (for example, evidentia: one concrete case, rationale section).]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "qualities of style," rhetoric.byu.edu. CC BY 3.0.
