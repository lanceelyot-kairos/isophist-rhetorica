---
id: declamation
title: Declamation
kind: term
in_set: "[[rhetorical-pedagogy]]"
names:
  greek: [melete]
  latin: [declamatio]
  english: [declamation, practice oration]
description: "Complete practice speeches on specific cases, the last stage of rhetorical training, divided into suasoriae and controversiae."
answers_question: "What were declamations, and how did suasoriae and controversiae differ?"
part_of: ["[[rhetorical-pedagogy]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[progymnasmata]]", "[[rhetorical-exercises]]", "[[deliberative]]", "[[judicial]]", "[[progymnasma-impersonation]]", "[[progymnasma-law]]", "[[in-utramque-partem]]", "[[kairos]]"]
domain: stable
status: draft
sources:
  - Seneca the Elder, Suasoriae and Controversiae
  - Quintilian 2.10
  - Burton, Silva Rhetoricae, Declamation
silva_url: https://rhetoric.byu.edu/Declamation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [declamation, suasoria, controversia, practice speech, melete]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Declamation

## What declamation is
<!-- type: concept -->

Declamation comes from the Latin *declamatio*. Its Greek name is *melete*, "practice," and in English it is also called a practice oration.

Declamations were the complete practice speeches that crowned a rhetorical education, after the preliminary [progymnasmata](../progymnasmata/progymnasmata.md). Where those exercises handled general themes (as in [thesis](../progymnasmata/progymnasma-thesis.md)), a declamation applied a theme to a specific person or practical problem, a *hypothesis*. A specific case gave students a [kairos](../encompassing-terms/kairos.md) and an [audience](../encompassing-terms/audience.md), and so the need for [decorum](../encompassing-terms/decorum.md) across a whole speech.

There were two kinds. The *suasoria* was [deliberative](../branches-of-oratory/deliberative.md): the student advised a historical or mythical figure facing a decision, usually an ethical dilemma, with special attention to dividing the argument. The *controversia* was [forensic](../branches-of-oratory/judicial.md): given a law and a situation that broke it, the student argued as plaintiff or defendant, in character, sometimes inventing a backstory for the client, and delivered a complete speech with introduction, statement of facts, proofs and conclusion.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | melete |
| Latin | declamatio |
| English | declamation, practice oration |
| Suasoria | Deliberative practice; advising a figure on a decision ("Should Agamemnon sacrifice Iphigenia?") |
| Controversia | Forensic practice; arguing an imaginary legal case in character |
| Related exercises | [Impersonation](../progymnasmata/progymnasma-impersonation.md) (character), [law](../progymnasmata/progymnasma-law.md) (defending or attacking a law), [in utramque partem](../figures-of-balance/in-utramque-partem.md) (arguing both sides) |
| Related | [Progymnasmata](../progymnasmata/progymnasmata.md), [rhetorical exercises](rhetorical-exercises.md), [deliberative oratory](../branches-of-oratory/deliberative.md), [judicial oratory](../branches-of-oratory/judicial.md), [impersonation](../progymnasmata/progymnasma-impersonation.md), [law](../progymnasmata/progymnasma-law.md), [in utramque partem](../figures-of-balance/in-utramque-partem.md), [kairos](../encompassing-terms/kairos.md) |

## When it works and when it misfires
<!-- type: principle -->

Declamation trained the whole art at once: [invention](../canons-of-rhetoric/invention.md), [arrangement](../canons-of-rhetoric/arrangement.md) and [style](../canons-of-rhetoric/style.md) under the pressure of a specific case. Surviving controversiae show it could also become display for its own sake, with ingenious cases and showy figures, which ancient critics already complained about. The exercise works only while the case stays close enough to real decisions that the student has to weigh what an actual listener would accept.

In workplace training the same structure turns up as the case memo or the mock pitch, where a writer argues one specific decision to one named reader. It loses its value when the case is so contrived that no real reader would ever face it.

## Example: a modern suasoria
<!-- type: example -->

In a product strategy course, each student writes a one-page memo advising a named founder whether to open-source the company's core library. The founder and the dilemma are realistic: competitors are catching up, but the library is the company's main asset. The memo must recommend one course and answer the strongest objection to it.

A suasoria was the declamation in which students advised a historical figure facing a decision. The modern version keeps the structure: a specific person, a real dilemma, a recommendation. Students who write the memo learn more about [deliberative](../branches-of-oratory/deliberative.md) argument than students who write a general essay about open source, because they have to commit.

## Machine rhetorics: a sparring partner
<!-- type: machine-rhetorics -->

A model can play the opposing side or the audience in a declamation exercise. A student drafts the memo, then asks the model to respond as the founder, raising the objection a founder would most likely raise. The student revises to answer it. The model does not write the memo. It plays the listener.

**Claim:** A language model can play the opposing side or the audience in a declamation exercise.

**Grounds:** Assigning the model the listener's role gives the student a responsive audience without the model writing the argument.

**Qualifier:** The student should still test the argument on a human reader before treating it as finished.

The block below applies declamation inside a larger prompt that already states the task.

```markdown
## Principle: declamation
Respond to the memo in the Reference section as the person it
addresses, raising the strongest objection that person would have.
- Stay in role.
- Raise one objection, specifically.
- Do not rewrite the memo.

## Reference: memo and person
[Paste the memo and describe the person it advises.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "declamation," rhetoric.byu.edu. CC BY 3.0.
