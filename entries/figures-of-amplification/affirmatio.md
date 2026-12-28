---
id: affirmatio
title: Affirmatio
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: []
  latin: [affirmatio]
  english: [affirmation, assertion]
description: "Stating something as though it had been disputed or asked about, though it has not been."
answers_question: "What is affirmatio?"
part_of: ["[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[cataphasis]]", "[[anthypophora]]", "[[erotema]]"]
domain: stable
status: draft
sources:
  - Bullinger 487, 960
silva_url: https://rhetoric.byu.edu/Figures/A/affirmatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [affirmatio, assertion, emphasis, affirmation]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Affirmatio

## What affirmatio is
<!-- type: concept -->

Affirmatio comes from the Latin for "assertion." In English it is called affirmation or assertion.

It is a general figure of emphasis: stating something as though it had been disputed or as an answer to a question, when it has not been. The English "affirmation" also names [cataphasis](../figures-of-semantic-inversion/cataphasis.md), a different figure. Affirmatio supplies an imagined challenge so that the statement lands as a rebuttal.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | af-fir-ma'-ti-o |
| Greek | None recorded |
| Latin | affirmatio |
| English | affirmation, assertion |
| Related | [Cataphasis](../figures-of-semantic-inversion/cataphasis.md), [anthypophora](../figures-of-refutation/anthypophora.md), [erotema](../figures-of-refutation/erotema.md) |

## When it works and when it misfires
<!-- type: principle -->

Answering an unasked question gives a claim the force of a reply. It works when the audience half-held the doubt, and seems defensive when no one did. It also misfires when the answer comes without evidence, because a bare "yes" only repeats the claim more loudly.

In professional writing affirmatio fits the opening of an incident report, an FAQ or a reply to stakeholders, where readers arrive with a question already in mind. Name the doubt they actually hold, answer it with its evidence in a sentence or two, and then move to the main finding.

## Example: an incident report that clears the ground
<!-- type: example -->

After a failed database restore, the operations team's incident report begins: "Yes, the backups ran every night. Every one of the last 30 completed and passed its checksum. The failure was in restoring them: the restore script pointed to a storage bucket that was retired in January."

The opening "yes" treats a question no one has formally raised as if it had been asked, because everyone reading has it in mind. Executives heard "backup failure" and assumed the backups were missing. The affirmatio clears that assumption in the first sentence, with evidence, so the real finding arrives without competition. Without it, the report would spend two paragraphs before the reader stopped wondering about the wrong thing.

## Machine rhetorics: answering a doubt no one has
<!-- type: machine-rhetorics -->

A model drafting the same report opens with "Contrary to some concerns, our team remains committed to data safety." The sentence answers a doubt nobody raised and, worse, plants one. Affirmatio works only when the doubt is real for this audience and the answer comes with evidence.

**Claim:** Generated text often answers objections no one raised.

**Grounds:** Affirmatio helps when the doubt is real for the audience. Otherwise it plants a doubt the reader did not have.

**Qualifier:** Ask the writer, not the model, which doubts the audience actually holds.

The block below applies affirmatio inside a larger prompt that already states the task.

```markdown
## Principle: affirmatio
Open by answering the one doubt named in the Reference section, with
evidence, then move to the main finding.
- Answer only that doubt. Do not raise others.
- Give the evidence in the same sentence or the next.
- Keep the answer to two sentences.

## Reference: the doubt
[State the doubt this audience already holds and the evidence that answers it.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "affirmatio," rhetoric.byu.edu. CC BY 3.0.
- Bullinger 487, 960 (cited by Silva).
