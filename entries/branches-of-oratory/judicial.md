---
id: judicial
title: Judicial oratory
kind: term
in_set: "[[branches-of-oratory]]"
names:
  greek: [dikanikos]
  latin: [genus iudiciale]
  english: [judicial oratory, forensic oratory]
description: "The branch of oratory concerned with past actions, aimed at accusing or defending."
answers_question: "What is judicial oratory, and where does it appear outside courts?"
part_of: ["[[branches-of-oratory]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[deliberative]]", "[[epideictic]]", "[[stasis]]", "[[special-topics-judicial]]", "[[declamation]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 1.3; 1.10-15
  - Cicero, De Inventione 2.4-51
  - Cicero, Topica 23.92
  - Peter A. O'Connell, The Rhetoric of Seeing in Attic Forensic Oratory (2017)
silva_url: https://rhetoric.byu.edu/Branches%20of%20Oratory/Judicial.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [judicial, forensic, accusation, defense, justice]
date_drafted: 2026-12-16
review_status: reviewed
reviewed_on: 2026-12-28
---

# Judicial oratory

## What judicial oratory is
<!-- type: concept -->

Judicial oratory, also called forensic, began in the law courts. Aristotle called it *dikanikos*, the kind of speech that belongs to a lawsuit, and Latin writers called it *genus iudiciale*.

It argues about past events, either to accuse or to defend, using the special topics Aristotle assigned to it: [the just and the unjust](../topics-of-invention/special-topics-judicial.md). Its exercise in schools was the *controversia*, a mock legal case (see [declamation](../rhetorical-pedagogy/declamation.md)).

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | dikanikos |
| Latin | genus iudiciale |
| English | judicial oratory, forensic oratory |
| Related | [Deliberative oratory](deliberative.md), [epideictic oratory](epideictic.md), [special topics of judicial oratory](../topics-of-invention/special-topics-judicial.md), [stasis](../canons-of-rhetoric/stasis.md), [declamation](../rhetorical-pedagogy/declamation.md) |

## When it works and when it misfires
<!-- type: principle -->

Judicial writing must settle what happened before it can judge it. [Stasis](../canons-of-rhetoric/stasis.md) gives the order of questions: did it happen, what was it, how serious was it, and is this the right place to decide it. Judicial writing goes wrong when blame is assigned before the facts are agreed.

It also needs a standard that both sides accept. The special topics of justice and injustice ask whether an act broke a law or an agreement, so the writer has to name which law or agreement before the record means anything.

The people who judge were not there. Peter O'Connell shows in *The Rhetoric of Seeing in Attic Forensic Oratory* (2017) that Athenian litigants used the language of seeing and showing to plant images of events in jurors' minds. Listeners came to know what they had not seen.

An incident review has the same problem. Its readers did not watch the release go out, so it works when it lets them see the record for themselves: the timestamp, the log entry, the line in the guide. It misfires when the picture runs ahead of the evidence and the review shows a scene the record does not support.

## Example: the incident review after a failed release
<!-- type: example -->

A documentation team ships a release on a Friday with the wrong API version in its install guide. Customers follow the guide, their builds break, and support takes 140 tickets over the weekend. The incident review is the judicial document. It looks back, sets the events against a standard and asks where they parted.

The team's standard is its release checklist. Step 6 requires a second reviewer to run every install step on a clean machine before sign-off. The review lays the record beside that step: "On release day step 6 was marked done at 4:12 p.m. The reviewer's notes show the text was read against the changelog, but no clean-machine run appears in the build log. The guide named version 3.2. The release shipped 3.4." Each finding follows the same shape: what the standard required, what happened, where they differ.

The review's job ends with its findings. It assigns no blame to a person, because its question is whether the process held, and it proposes no fix, because weighing fixes is a deliberative question for a later document. A review that settles the facts first gives that later proposal something solid to argue from.

## Machine rhetorics: an invented cause
<!-- type: machine-rhetorics -->

Give a model the build log and the chat thread from release day and ask it to "write up what happened." The thread never says why the clean-machine run was skipped, but the draft does: "Under time pressure before the weekend, the reviewer skipped the install test." The sentence is fluent and plausible, and nothing in the record supports it. In a judicial document that one invented step moves responsibility onto a person.

**Claim:** Generated timelines and incident summaries need checking against the record, because a model fills gaps with plausible events.

**Grounds:** Models write fluent narrative from partial information, and judicial writing turns on exactly the gaps a narrative smooths over.

**Qualifier:** Naming the branch and the record in the prompt reduces this. It does not remove the need to check.

The prompt block below applies the branch. Drop it into a larger prompt that already states the task.

```markdown
## Principle: branch of oratory
This document is judicial. It looks at the past and asks whether
what happened met a standard.
- Judge the events against the standard in the Reference section.
- State each finding as: what the standard required, what happened,
  where they differ.
- Use only events in the record. Where the record is silent, say
  "The record does not show" instead of supplying a cause.
- Leave out recommendations and praise or blame of individuals.

## Reference: the standard and the record
[Paste the checklist or policy, then the logs, tickets or messages.]
```

With the block, the same draft reads: "The record does not show why the clean-machine run was not performed."

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "judicial oratory," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 1.10-15; Cicero, *De Inventione* 2.4-51; Cicero, *Topica* 23.92 (cited by Silva).
- Aristotle, *Rhetoric* 1.3 (*dikanikos*, the judicial kind).
- Peter A. O'Connell, *The Rhetoric of Seeing in Attic Forensic Oratory* (University of Texas Press, 2017). <https://ubcpress.ca/the-rhetoric-of-seeing-in-attic-forensic-oratory>
