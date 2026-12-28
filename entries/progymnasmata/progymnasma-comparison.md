---
id: progymnasma-comparison
title: Comparison
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [synkrisis]
  latin: [comparatio]
  english: [comparison]
description: The tenth progymnasma, in which a student sets two subjects side by side, praising both or praising one and blaming the other, point by point.
answers_question: How did students write a comparison, and why must the two subjects be treated together?
position: 10
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-impersonation]]"]
follows: ["[[progymnasma-vituperation]]"]
opposes: []
prepares_for: ["[[epideictic]]", "[[deliberative]]"]
employs: ["[[parallelism]]", "[[antithesis]]"]
related: ["[[progymnasma-encomium]]", "[[progymnasma-vituperation]]"]
domain: stable
status: draft
sources:
  - Quintilian, Institutio Oratoria 2.4.21
  - Aphthonius, Progymnasmata, on comparison
  - Plutarch, Parallel Lives, comparison of Demosthenes and Cicero
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Comparison.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [comparison, synkrisis, parallelism, evaluation]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Comparison

## What the comparison exercise is
<!-- type: concept -->

Comparison is *synkrisis* in Greek and *comparatio* in Priscian's Latin.

It combines the two exercises before it. The student either writes a double [encomium](progymnasma-encomium.md), praising two subjects, or pairs an encomium with a [vituperation](progymnasma-vituperation.md), praising one and blaming the other. The headings are the same: origins, upbringing, deeds, epilogue.

The handbooks insisted on one rule above the others. The two subjects are treated together, heading by heading, not one after the other. A comparison written as two separate portraits leaves the reader to do the comparing.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | synkrisis |
| Latin | comparatio (Priscian) |
| Set and position | [Progymnasmata](progymnasmata.md), 10 of 14 |
| Previous and next | [Vituperation](progymnasma-vituperation.md), [impersonation](progymnasma-impersonation.md) |
| Built from | [Encomium](progymnasma-encomium.md) and [vituperation](progymnasma-vituperation.md) |
| Classical models | Achilles and Hector (Aphthonius); Plutarch's paired *Lives*, such as Demosthenes and Cicero |
| Related figures | [Parallelism](../figures-of-parallelism/parallelism.md), [antithesis](../figures-of-balance/antithesis.md) |

## How to write a comparison
<!-- type: task -->

1. Open with an introduction.
2. Compare the two subjects' origins: people, country, ancestors, parents.
3. Compare their upbringing: education, training, laws.
4. Compare their deeds, as results of qualities of mind, body and fortune.
5. Close with an epilogue that urges the audience to imitate one, or both, or with a prayer.

At every step, set the two side by side in the same sentence or paragraph.

## When it works and when it misfires
<!-- type: principle -->

Comparison works when the two subjects share enough to be measured on the same headings. Comparing unlike things produces a list of differences with no conclusion.

Parallel treatment does the persuasive work. When the reader sees the same question answered for both subjects in one place, the difference becomes visible without the writer having to assert it.

## Example: two onboarding guides
<!-- type: example -->

Subjects: a long onboarding manual and a short checklist with links.

The manual was written by a committee over several years. The checklist took one writer a week (origins). The manual grew by adding a chapter for every new tool. The checklist grew by removing any step that new hires skipped (upbringing).

New hires read the first chapter of the manual and then asked colleagues. They finished the checklist on day one and asked better questions (deeds). Keep the manual as reference, and hand people the checklist first (epilogue).

## Machine rhetorics: parallel treatment in a table
<!-- type: machine-rhetorics -->

Asked to compare two onboarding guides, a model produces a table with ten rows. The manual gets detailed entries. The checklist gets "N/A" in four rows, because the model filled the table from the manual's features. The exercise's rule, treat both subjects under the same headings with equal care, is the check that catches it.

**Claim:** The comparison table, a common form in AI-assisted writing, is the synkrisis rule made visual, and it fails in the same way the exercise warned against when the rows do not share headings.

**Grounds:** A table forces each subject to answer the same questions, which is the parallel treatment the handbooks required. Generated comparisons in prose, by contrast, often describe one option fully and then the other, leaving the reader to line them up.

The block below applies comparison inside a larger prompt that already states the task.

```markdown
## Principle: comparison
Compare the two subjects in the Reference section under the same
headings, giving each the same depth.
- Use the encomium headings: origins, upbringing, deeds, comparison.
- Write one sentence for each subject under each heading.
- Do not mark a heading "not applicable" for one subject only.

## Reference: subjects
[Describe both subjects with facts for each heading.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: comparison," rhetoric.byu.edu. CC BY 3.0.
- Quintilian, *Institutio Oratoria* 2.4.21 (cited by Silva).
- Aphthonius, *Progymnasmata*, on comparison. Translation in Kennedy, *Progymnasmata* (2003).
- Plutarch, *Parallel Lives*, comparison of Demosthenes and Cicero (cited by Silva).
