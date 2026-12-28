---
id: distributio
title: Distributio
kind: term
in_set: "[[figures-of-division]]"
names:
  greek: []
  latin: [distributio]
  english: [apportionment, division]
description: "Assigning roles or duties to each person in a list, sometimes with a conclusion drawn from the division."
answers_question: "What is distributio?"
part_of: ["[[figures-of-division]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[merismus]]", "[[diaeresis]]", "[[taxis]]", "[[dialysis]]", "[[prosapodosis]]", "[[enumeratio]]", "[[eutrepismus]]"]
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.22.32
silva_url: https://rhetoric.byu.edu/Figures/D/distributio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [distributio, roles, duties, division]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Distributio

## What distributio is
<!-- type: concept -->

Distributio is Latin for "apportionment." Its English names are apportionment and division.

It assigns roles or duties to each member of a list of people, sometimes drawing a conclusion from the division. Silva's example sets out the jobs of prosecutor, defense, witness and judge, then argues that a witness who accuses has taken the prosecutor's job. The term is sometimes simply a synonym for [diaeresis](diaeresis.md) or [merismus](merismus.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | dis-tri-bu'-ti-o |
| Greek | None recorded |
| Latin | distributio |
| English | apportionment, division |
| Topic of invention | Division, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Merismus](merismus.md), [diaeresis](diaeresis.md), [taxis](taxis.md), [dialysis](dialysis.md), [prosapodosis](../figures-of-reasoning/prosapodosis.md), [enumeratio](../figures-of-amplification/enumeratio.md), [eutrepismus](../figures-of-amplification/eutrepismus.md) |

> [!note] For Lance
> Kept under its Latin name, since Silva gives no Greek one.

## When it works and when it misfires
<!-- type: principle -->

Distributio persuades because it makes a role violation visible: once each part has its duty, a step out of place stands out. It misfires when duties overlap or when a duty belongs to no one, because then the division hides the gap it was meant to show.

Saying who does what is the core of process documentation. In a workplace plan, give each duty to exactly one role and say what it looks like when one role takes on another's work.

## Example: duties that exclude each other
<!-- type: example -->

A company's incident response plan uses distributio, assigning a duty to each role: "The incident lead decides. The communications lead tells customers. The engineers fix. The scribe writes everything down." The plan then draws a conclusion from the division: "When engineers start posting customer updates, the plan has broken."

Each duty excludes the others, which is what makes the division useful. During an outage, nobody wonders who updates the status page. The conclusion turns the list into a diagnostic: the team learns to spot when roles have collapsed, usually because the lead has started fixing things instead of deciding.

## Machine rhetorics: roles without boundaries
<!-- type: machine-rhetorics -->

Generated project plans often list roles with overlapping duties: "The project manager coordinates communication; the team lead ensures stakeholder alignment." Distributio is a useful revision check on any plan a model drafts. Does each duty belong to exactly one role?

**Claim:** Generated project plans often list roles without assigning duties that exclude each other.

**Grounds:** Distributio is a useful revision check on any plan a model drafts: does each duty belong to exactly one role?

The block below applies distributio inside a larger prompt that already states the task.

```markdown
## Principle: distributio
Assign each duty in the Reference section to exactly one role.
- Give each role one sentence: the role, then its duty.
- Check that no duty appears under two roles.
- End with one sign that the division has broken down.

## Reference: roles and duties
[List the roles and the duties to assign.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "distributio," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.22.32 (cited by Silva).
