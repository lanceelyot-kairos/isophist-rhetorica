---
id: insinuatio
title: Insinuatio
kind: term
in_set: "[[figures-of-ethos]]"
names:
  greek: []
  latin: [insinuatio]
  english: [the subtle approach]
description: "An indirect method for securing goodwill in the introduction of a speech."
answers_question: "What is insinuatio, and when is an indirect opening needed?"
part_of: ["[[figures-of-ethos]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[protherapeia]]", "[[comprobatio]]", "[[exordium]]", "[[ethos]]"]
domain: stable
status: draft
sources:
  - Quintilian 4.1.42
  - Rhetorica ad Herennium 1.6.9-1.7.11
silva_url: https://rhetoric.byu.edu/Figures/I/insinuatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [insinuatio, exordium, goodwill, indirect opening]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Insinuatio

## What insinuatio is
<!-- type: concept -->

Insinuatio, Latin for "winning sympathy," is a method for securing goodwill in the [exordium](../parts-of-an-oration/exordium.md). Silva gives a brief definition citing Quintilian. Classical rhetoric distinguished two openings: the direct opening (principium) for an audience that is already receptive, and insinuatio for an audience that is hostile, tired or offended by the cause. Insinuatio approaches indirectly, by a story, a concession or a shared concern, and arrives at the speaker's position only once the audience is listening.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | in-sin-u-a'-ti-o |
| Greek | None recorded |
| Latin | insinuatio |
| English | the subtle approach |
| Related | [Protherapeia](protherapeia.md), [comprobatio](comprobatio.md), [exordium](../parts-of-an-oration/exordium.md), [ethos](../persuasive-appeals/ethos.md) |

## When it works and when it misfires
<!-- type: principle -->

A hostile audience resists a speaker who states their case at once. An indirect opening earns a hearing first, and it fails if the audience feels manipulated when the real point arrives.

## Example: an indirect opening for a hostile room
<!-- type: example -->

A platform engineer wants to propose an observability tool that the team rejected a year ago as "more dashboards nobody reads." Opening with the tool would end the conversation. The engineer uses insinuatio instead, the indirect opening for an unreceptive audience.

The talk opens with last month's three-day outage and asks the team one question: what would have caught it sooner? The team names the gap themselves: nobody could see which service was slow. Only then does the engineer show the tool, configured to answer exactly that question, with no dashboards at all. The team agrees to a two-week trial.

## Machine rhetorics: the thesis first
<!-- type: machine-rhetorics -->

Generated persuasive writing leads with the thesis by default. Direct openings suit most professional writing, but a hostile audience needs insinuatio. The writer has to tell the model the audience is against the idea.

**Claim:** Generated persuasive writing leads with the thesis by default.

**Grounds:** Direct openings suit most professional writing, but a hostile audience needs insinuatio. The writer has to tell the model the audience is against the idea.

The block below applies insinuatio inside a larger prompt that already states the task.

```markdown
## Principle: insinuatio
The audience in the Reference section is against this proposal. Open
indirectly.
- Begin with a problem the audience already feels.
- Ask them to name what would solve it.
- Introduce the proposal only after they have named the need.

## Reference: audience and objection
[Describe the audience, what they rejected before and why.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "insinuatio," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 4.1.42 (cited by Silva); *Rhetorica ad Herennium* 1.6.9-1.7.11 on the two kinds of introduction.
