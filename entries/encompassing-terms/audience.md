---
id: audience
title: Audience
kind: term
in_set: "[[encompassing-terms]]"
names:
  greek: []
  latin: []
  english: [audience]
description: "Those who will hear or read a text, whose expectations shape how it is composed and received."
answers_question: "How does audience shape rhetorical choices, and why do texts often have more than one?"
part_of: ["[[encompassing-terms]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[kairos]]", "[[decorum]]", "[[pathos]]", "[[ethos]]", "[[rhetorical-analysis]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Encompassing%20Terms/audience.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [audience, readers, secondary audience, doxa]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Audience

## What audience is
<!-- type: concept -->

All rhetorical discourse is composed for those who will hear or read it. [Rhetorical analysis](../rhetorical-pedagogy/rhetorical-analysis.md) always asks how an audience shapes a text and how it responds. In classical rhetoric, audience was tied to the settings of the [branches of oratory](../branches-of-oratory/branches-of-oratory.md): courts, assemblies, ceremonies.

Later theorists added multiple audiences: the secondary readers of a printed speech, or the onstage and offstage listeners in a play. Rhetoric's attention to audience stands in contrast to philosophy's preference for truth over public opinion (*doxa*), a contrast Plato draws in the *Gorgias*.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | None recorded |
| English | audience |
| Related | [Kairos](kairos.md), [decorum](decorum.md), [pathos](../persuasive-appeals/pathos.md), [ethos](../persuasive-appeals/ethos.md) |

## When it works and when it misfires
<!-- type: principle -->

Writers serve readers best when they name the primary audience and notice the secondary ones. A text that tries to suit everyone equally tends to suit no one. Attention to audience misfires in two ways. The writer guesses the reader's needs without checking, or writes for the reader who is easiest to please, such as the boss, and loses the one who has to act on the text.

In workplace writing the same document often reaches several readers with different jobs. Decide which reader the order of the document serves, then give the others a labeled section they can find without reading the rest.

## Example: one incident summary, three readers
<!-- type: example -->

After a payment outage, a site reliability engineer writes the incident summary. It goes to three readers at once: the engineers who will fix the cause, the managers who need the impact, and a customer success lead who has to explain the outage to twelve affected clients tomorrow morning.

The first draft follows the order of the investigation, so the impact appears in paragraph five and the client-ready explanation nowhere. The revision orders the content for the primary reader, the managers who will decide on follow-up work: impact first (41 minutes, 3,200 failed payments, all retried successfully). Then labeled sections: "Cause (for engineering)" with the log details, and "What to tell clients" with three sentences the success lead can reuse as written. Each reader finds their part without reading the others.

## Machine rhetorics: the model as audience
<!-- type: machine-rhetorics -->

A writer prompts a model with "summarize incident log, impact, cause, next steps." The output is terse and full of internal terms, fitted to the prompt's style rather than to any human reader. A second prompt describes the three human readers and what each must do next, and the draft comes back with the labeled sections above.

**Claim:** In AI-assisted writing there are at least two audiences: the model that reads the prompt and the people who read the output.

**Grounds:** Prompts written only for the model (terse, keyword-heavy) often produce output poorly fitted to the human reader, while prompts that describe the human reader yield better-fitted text.

**Qualifier:** Describing the reader helps more than describing the format. Give both when the format matters.

The block below applies audience inside a larger prompt that already states the task.

```markdown
## Principle: audience
Write for the human readers named in the Reference section, not for
the prompt.
- Order the content for the primary reader.
- Give each secondary reader a labeled section with what they need.
- Use terms each reader already uses.

## Reference: the readers
[Name each reader, what they already know and what they must do after reading.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "audience," rhetoric.byu.edu. CC BY 3.0.
- Silva Rhetoricae lists no primary sources on this page; it refers readers to Plato's *Gorgias*.
