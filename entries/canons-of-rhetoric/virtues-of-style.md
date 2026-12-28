---
id: virtues-of-style
title: Virtues of style
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: [aretai lexeos, hellenismos, saphaneia, enargeia, to prepon, kataskeue]
  latin: [virtutes dicendi, latinitas, perspicuitas, evidentia, aptum, ornatus]
  english: [virtues of style, norms of style]
description: "The norms of good style: correctness, clarity, vividness, propriety and ornateness, against which the vices are measured."
answers_question: "What are the virtues of style, and how do they relate to figures and vices?"
part_of: ["[[style]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[style]]", "[[figures-of-vice]]", "[[decorum]]", "[[enargia]]", "[[levels-of-style]]", "[[qualities-of-style]]", "[[imitation]]", "[[barbarism]]", "[[solecism]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.5
  - Rhetorica ad Herennium 4.11.12
  - Quintilian 8.1-8.3
  - Cicero, De Inventione 1.7
  - Trebizond 65v-66v
silva_url: https://rhetoric.byu.edu/Canons/Style/Style-Virtues.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [virtues of style, correctness, clarity, evidentia, propriety, ornatus]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Virtues of style

## What the virtues of style are
<!-- type: concept -->

The virtues of style are called *aretai lexeos* in Greek and *virtutes dicendi* in Latin. In English they are also called the norms of style.

They go back to Theophrastus and Demetrius, students of Aristotle, and were taken up by Cicero and Quintilian. They are less consistently carried through the tradition than other categories, but they organize the concerns of [style](style.md), show how rhetoric relates to grammar and give positive terms against which to understand the [stylistic vices](../figures-of-vice/figures-of-vice.md). Silva suggests reading them as norms that a writer can depart from productively (a figure) or unproductively (a vice). Models that showed these virtues were the objects of [rhetorical analysis](../rhetorical-pedagogy/rhetorical-analysis.md) and [imitation](../rhetorical-pedagogy/imitation.md).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | aretai lexeos, hellenismos, saphaneia, enargeia, to prepon, kataskeue |
| Latin | virtutes dicendi, latinitas, perspicuitas, evidentia, aptum, ornatus |
| English | virtues of style, norms of style |
| 1. Correctness or purity | Latinitas, sermo purus (hellenismos): following a language's norms of vocabulary, grammar and usage |
| 2. Clarity | Perspicuitas (saphaneia): intelligibility; proper terms, straightforward order, no ambiguity or obscurity |
| 3. Vividness ("evidence") | Evidentia ([enargia](../figures-of-description/enargia.md)): setting things before the eyes, reaching the emotions as clarity reaches the understanding |
| 4. Propriety | Aptum, decorum (to prepon): words fitted to the subject; see [decorum](../encompassing-terms/decorum.md) |
| 5. Ornateness | Ornatus (kataskeue): the aesthetic qualities of language, including sound and rhythm |
| Related | [Style](style.md), [stylistic vices](../figures-of-vice/figures-of-vice.md), [decorum](../encompassing-terms/decorum.md), [enargia](../figures-of-description/enargia.md), [levels of style](levels-of-style.md), [qualities of style](qualities-of-style.md), [imitation](../rhetorical-pedagogy/imitation.md) |

## How the virtues trade off
<!-- type: principle -->

The virtues pull against each other. A departure from correctness in a single word is a grammatical vice ([barbarism](../figures-of-vice/barbarism.md)) or a rhetorical virtue ([metaplasm](../metaplasm/metaplasm.md)). In a group of words it is a [solecism](../figures-of-grammar/solecism.md) or a figure.

Clarity and ornateness are in natural tension: old, coined or metaphorical words can improve ornament while threatening clarity, and Quintilian lists figures that, pushed too far, produce obscurity ([adianoeta](../figures-of-obscuring/adianoeta.md), [amphibologia](../figures-of-vice/amphibologia.md), [skotison](../figures-of-vice/skotison.md)). Clarity is often a golden mean, neither too brief (obscure) nor too long (tedious).

In workplace writing the usual trade is ornament for clarity, on a product page or in instructions, where readers want the facts first.

## Example: trading ornament for clarity
<!-- type: example -->

A cloud storage startup's product page headline reads "Where your data finally feels at home." The marketing team likes it. Analytics show visitors leave the page in under ten seconds.

A writer reviews the page against the virtues. Correctness: fine. Clarity: weak, since nothing says what the product does. Propriety: off, because the page's readers are comparing tools and want facts.

Vividness: present, but spent on the wrong thing. Ornament: heavy. The revision reads "Store, search and share every file in one place," with the price and storage limit directly beneath.

It gives up ornament for clarity and propriety, which is the right trade for readers who are deciding whether to buy. Time on the page doubles in two weeks.

## Machine rhetorics: virtues as a rubric
<!-- type: machine-rhetorics -->

A team uses a model to review fifty generated product descriptions. Asked whether each is "good," the model approves nearly all of them. Asked to rate each on correctness, clarity, propriety for the stated reader, vividness and restraint in ornament, separately, it flags a dozen whose clarity and propriety are low even though their grammar is perfect.

**Claim:** The five virtues of style make a sturdier rubric for evaluating generated prose than generic ratings of "quality."

**Grounds:** Model output usually scores well on correctness and acceptably on clarity, while propriety (fit to audience and subject) and vividness vary most. Rating each virtue separately shows where a draft needs work.

**Qualifier:** A model's ratings are a first pass. Spot-check the ones it approves.

The block below applies virtues of style inside a larger prompt that already states the task.

```markdown
## Principle: virtues of style
Evaluate this draft against the five virtues of style, one at a time.
- Rate correctness, clarity, propriety, vividness and ornament
  separately, from 1 to 5.
- For any rating below 4, quote the sentence that earned it and
  suggest one fix.
- Judge propriety against the reader in the Reference section.

## Reference: the reader
[Describe who will read this and what they are deciding.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "virtues of style," rhetoric.byu.edu. CC BY 3.0.
