---
id: canons-of-rhetoric
title: Canons of rhetoric
kind: set
names:
  greek: []
  latin: [officia oratoris]
  english: [canons of rhetoric, the five canons]
description: "The five traditional divisions of rhetoric: invention, arrangement, style, memory and delivery."
answers_question: "What are the five canons of rhetoric, and what are they used for?"
part_of: []
members: ["[[invention]]", "[[arrangement]]", "[[style]]", "[[memory]]", "[[delivery]]", "[[stasis]]", "[[virtues-of-style]]", "[[levels-of-style]]", "[[qualities-of-style]]"]
ordered: true
domain: stable
status: draft
sources:
  - Cicero, De Inventione 1.7
  - Cicero, De Oratore 1.31.142
  - Quintilian 3.3
  - Melanchthon A8v
  - Steven Holmes, review of Collin Gifford Brooke, Lingua Fracta (Enculturation 7, 2010)
silva_url: https://rhetoric.byu.edu/Canons/Canons.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [canons, invention, arrangement, style, memory, delivery]
date_drafted: 2026-12-16
review_status: reviewed
reviewed_on: 2026-12-28
---

# Canons of rhetoric

## What the canons of rhetoric are
<!-- type: concept -->

The canons of rhetoric are the five traditional divisions of the art. Latin writers called them the *officia oratoris*, the duties of the orator.

They follow roughly the stages of preparing and giving a speech: finding what to say, ordering it, putting it into words, holding it in mind and performing it. The canons serve two purposes. They give a template for criticizing discourse, and a pattern for rhetorical education.

Treatises across the centuries were organized by these five, though memory and delivery usually received less attention. Rhetoric shared invention and arrangement with dialectic, and when the two disciplines competed, rhetoric was sometimes reduced to style alone. This set also holds [stasis](stasis.md), the procedure within invention for finding the point at issue.

## The terms in this set
<!-- type: reference; part: members -->

| Canon | Latin | Concerns |
|---|---|---|
| 1. [Invention](invention.md) | inventio | Finding what to say |
| 2. [Arrangement](arrangement.md) | dispositio | Ordering it |
| 3. [Style](style.md) | elocutio | Putting it into words |
| 4. [Memory](memory.md) | memoria | Holding material in mind |
| 5. [Delivery](delivery.md) | actio, pronuntiatio | Presenting it |

Within invention: [stasis](stasis.md), the questions that locate the point at issue. Within style: [virtues of style](virtues-of-style.md), [levels of style](levels-of-style.md) and [qualities of style](qualities-of-style.md).

## Using the set today
<!-- type: principle -->

The canons map onto a modern writing process: research, outline, draft, manage knowledge, publish. The fit is loose, because writers move back and forth between stages, but each canon still names a decision that someone has to make.

Collin Gifford Brooke recasts all five for new media in *Lingua Fracta* (2009). In Steven Holmes's account of the book, arrangement moves from sequence to pattern, so that a database of related items lets relationships emerge. Memory moves from storage to persistence over time. Delivery becomes performance, a matter of how a technology is used, and a wiki page is an ongoing performance rather than a finished text.

Those shifts describe a documentation team's work well. Memory is knowledge management: the style guide, the content library, last year's approved proposals. What a team has stored, and can still find, shapes what it can say next. Delivery is the channel and the format as much as the voice. The same answer delivered as a PDF, a help page or a chatbot reply is three different performances.

The canons are most useful as a checklist of separate decisions. A document that reads badly can usually be traced to one canon that nobody owned.

## Example: one proposal through five canons
<!-- type: example -->

A documentation lead has a week to write a proposal for a new authoring tool. Invention comes first: support logs, writer time sheets and a pilot team's results supply the arguments. Arrangement puts the strongest number first and the cost second. Style keeps the sentences plain, because the readers are finance staff. Memory is the team's library of past proposals, where the lead finds last year's approved format. Delivery is a two-page PDF sent before the budget meeting, with a one-slide summary for the meeting itself.

Each canon is a separate decision, and the proposal fails if any one is skipped. The [invention](invention.md), [arrangement](arrangement.md) and [style](style.md) pages each work through their part in more detail.

## Machine rhetorics: the canons in an AI workflow
<!-- type: machine-rhetorics -->

A writer asks a model to "write a proposal for a new authoring tool" in one request. The draft invents plausible numbers (invention), buries the cost (arrangement) and opens with marketing language (style). Splitting the request by canon, first the arguments from supplied data, then an outline, then the prose, then the format, lets the writer check each step.

**Claim:** AI-assisted writing workflows can be analyzed canon by canon, and each canon fails differently.

**Grounds:** Models are often used for invention (brainstorming) and style (drafting and revising), while arrangement suffers in long outputs, memory depends on what the model is given and delivery depends on where the text is published.

**Qualifier:** This is a pattern from practice, not a tested result.

The block below splits one request by canon. Drop it into a larger prompt that already states the task, and run the steps one at a time, checking each before the next.

```markdown
## Principle: canons of rhetoric
Work through this document one canon at a time. Stop after each
step so the writer can check it.
1. Invention: list the arguments, using only the material in the
   Reference section. Mark any point the material does not support.
2. Arrangement: put the approved arguments in the order the reader
   needs them, and give each section one job.
3. Style: draft each section in the register the reader expects.
4. Memory: reuse the approved wording, terms and formats in the
   Reference section rather than inventing new ones.
5. Delivery: fit the draft to the channel and format named below.

## Reference: material, reader and channel
[Paste the data and sources, describe the reader, attach past
approved documents, and name where the text will be published.]
```

Each member page carries its own prompt block that applies its term inside a larger prompt.

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "canons of rhetoric," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *De Inventione* 1.7; *De Oratore* 1.31.142; Quintilian 3.3; Melanchthon A8v ("officia") (cited by Silva).
- Steven Keoni Holmes, "Ecologies of New Media Practice: A Review of *Lingua Fracta: Towards a Rhetoric of New Media* by Collin Gifford Brooke," *Enculturation* 7 (2010). <https://enculturation.net/node/315>
- Collin Gifford Brooke, *Lingua Fracta: Towards a Rhetoric of New Media* (Hampton Press, 2009).
