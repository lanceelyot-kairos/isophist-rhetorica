---
id: kairos
title: Kairos
kind: term
in_set: "[[encompassing-terms]]"
names:
  greek: [kairos]
  latin: [tempus speciale, occasio]
  english: [the opportune moment]
description: "The opportune occasion for speech: how a particular moment both calls for and limits what can be said."
answers_question: "What is kairos, and how does timing shape what a writer can say?"
part_of: ["[[encompassing-terms]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[audience]]", "[[decorum]]", "[[memory]]"]
domain: stable
status: draft
sources:
  - Quintilian 5.10.42-43, 3.6.26
  - Victorinus 1.21
  - Cicero, De Inventione 1.40
silva_url: https://rhetoric.byu.edu/Encompassing%20Terms/kairos.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [kairos, timing, occasion, context, exigence]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Kairos

## What kairos is
<!-- type: concept -->

Kairos is the Greek word for the opportune moment. Latin writers used *tempus speciale* and *occasio*.

It is the opportune moment for speech, the way a given context both calls for and constrains what one says. A writer alert to kairos weighs the place, the time and what this particular moment makes possible.

It is closely tied to [audience](audience.md), the largest variable in any situation, and to [decorum](decorum.md), the principle of fitting speech.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | kai'-ros |
| Greek | kairos |
| Latin | tempus speciale, occasio |
| English | the opportune moment |
| Related | [Audience](audience.md), [decorum](decorum.md), [memory](../canons-of-rhetoric/memory.md) |

## When it works and when it misfires
<!-- type: principle -->

The same message can succeed or fail on timing alone. Kairos asks writers to judge not only what is true and well put but whether now is the moment, and what this moment allows. It misfires when a writer says too much too early, before the facts are known, or waits so long that a correct message reads as an excuse.

In professional writing kairos often means splitting one message into several. A short update now tells readers what to do, and a fuller account follows once the team can write it accurately. Each piece should fit the moment it reaches the reader.

## Example: the right message at the right moment
<!-- type: example -->

A payment service goes down at 2:10 p.m. on a Friday. At 2:14 the status page shows: "Card payments are failing. We are investigating and will update by 2:45." At 2:45: "We have found the cause and are rolling out a fix. Payments queued since 2:10 will process automatically." At 3:20: "Resolved."

None of these messages explains the cause, and none should. Customers in those minutes need to know whether to retry and when to check back.

The full post-incident report, with the cause and the prevention plan, goes out on Tuesday, when customers can read it and the team knows enough to write it accurately. Posting the detailed report at 2:14 would have been impossible. Posting a two-line update on Tuesday would have looked evasive. Each message fits the moment it meets.

## Machine rhetorics: no sense of now
<!-- type: machine-rhetorics -->

A writer asks a model for "a status update about our payment outage." The draft apologizes at length, explains possible causes and promises improvements, which is a Tuesday document written for a Friday afternoon. Telling the model what time it is in the event, what customers are seeing and what they need to do now produces the short 2:14 message.

**Claim:** Models generate without an inherent sense of the present moment, so kairos has to come from the writer.

**Grounds:** A model's knowledge stops at a cutoff date, and it knows nothing of the reader's situation unless the prompt states it.

**Qualifier:** The writer has to supply the moment each time. A template prompt carries yesterday's moment.

The block below applies kairos inside a larger prompt that already states the task.

```markdown
## Principle: kairos
Write for this moment, which is described in the Reference section.
- Say what the reader is experiencing right now and what to do about
  it.
- Leave out explanation the reader cannot use yet.
- Give the time of the next update, if there will be one.

## Reference: the moment
[State what has just happened, what the reader is seeing, what is known and what is not.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "kairos," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 5.10.42-43 ("tempus speciale"), 3.6.26; Victorinus 1.21; Cicero, *De Inventione* 1.40 ("occasio") (cited by Silva).
