---
id: metalepsis
title: Metalepsis
kind: term
in_set: "[[figures-of-comparison]]"
names:
  greek: [metalepsis]
  latin: [transumptio]
  english: [transumption, the farfet]
description: "Referring to something through a remotely related thing, by a farfetched causal chain or an implied middle step."
answers_question: "What is metalepsis?"
part_of: ["[[figures-of-comparison]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metonymy]]", "[[catachresis]]", "[[hyperbole]]"]
domain: stable
status: draft
sources:
  - Quintilian 8.6.37-39
  - Puttenham (1589) 193
silva_url: https://rhetoric.byu.edu/Figures/M/metalepsis.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [metalepsis, transumption, causal chain, metonymy]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Metalepsis

## What metalepsis is
<!-- type: concept -->

Metalepsis comes from the Greek *meta*, "change," and *lambanein*, "to take." Its Latin name is *transumptio*, its English name is transumption, and Puttenham calls it "the farfet."

It refers to something through another thing that is only remotely related to it, either by a farfetched causal chain or by an implied intermediate substitution. It works as a metonymic substitution of one word for another that is itself figurative, often comic in its exaggeration. Its examples include "pallid death," which credits death with the paleness it causes in the body, and "He is such a lead foot," which means "he drives fast" only through the chain of heavy lead, heavy foot, pressed accelerator. It is closely related to [metonymy](metonymy.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | me-ta-lep'-sis |
| Greek | metalepsis |
| Latin | transumptio |
| English | transumption, the farfet |
| Related | [Metonymy](metonymy.md), [catachresis](../figures-of-vice/catachresis.md), [hyperbole](../figures-of-amplification/hyperbole.md) |

## When it works and when it misfires
<!-- type: principle -->

Metalepsis makes the audience walk the chain, and the walk is the pleasure. When the chain is too long or too obscure, the audience gives up and the figure fails. It also fails when only part of the audience knows the links, because anyone who misses one hears nonsense.

In workplace writing, metalepsis belongs in team channels and informal notes, where shared context keeps the chain short. In anything that travels beyond the group, such as a status report or a customer email, say the thing plainly.

## Example: a chain the team can follow
<!-- type: example -->

In a team chat, someone posts: "Who fed the build server after midnight?" Everyone knows what it means: who merged code that broke the overnight build.

The phrase runs through a chain. Feeding leads to eating, eating something bad leads to sickness, and a sick build server is a failed build. No one has to spell out the links, because the team has said "the build server is sick" for months.

Metalepsis like this works because the audience can reconstruct the chain from shared context. Posted in a company-wide channel, the same question would confuse most readers. Inside the team it is quick, a little funny, and pointed without being an accusation.

## Machine rhetorics: new chains and shared context
<!-- type: machine-rhetorics -->

Models handle conventional metalepsis well: they know "lead foot" means driving fast. Asked to invent a new one, they produce chains too long or too private for any audience to follow. A new metalepsis needs a chain the audience can reconstruct, which depends on context the writer has and the model may not.

**Claim:** Models handle conventional metalepsis well and invent new ones poorly.

**Grounds:** A new metalepsis needs a chain the audience can reconstruct, which depends on shared context.

The block below applies metalepsis inside a larger prompt that already states the task.

```markdown
## Principle: metalepsis
Use a metalepsis only if every link in its chain is listed in the
Reference section as familiar to this audience.
- Keep the chain to two or three steps.
- If any link is unfamiliar, say the thing plainly instead.

## Reference: shared expressions
[List the phrases and images this audience already uses.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "metalepsis," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 8.6.37-39; Puttenham (1589) 193 ("the farfet").
