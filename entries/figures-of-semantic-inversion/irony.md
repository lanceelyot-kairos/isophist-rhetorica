---
id: irony
title: Irony
kind: term
in_set: "[[figures-of-semantic-inversion]]"
names:
  greek: [eironeia, ironia]
  latin: [illusio, dissimulatio, simulatio]
  english: [the dry mock]
description: "Speaking so as to imply the contrary of what one says, often for mockery or jest."
answers_question: "What is irony as a trope, and what are its kinds?"
part_of: ["[[figures-of-semantic-inversion]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[antiphrasis]]", "[[paralipsis]]", "[[sarcasmus]]", "[[mycterismus]]", "[[epitrope]]", "[[litotes]]", "[[asteismus]]"]
domain: stable
status: draft
sources:
  - Quintilian 9.2.45-51
  - Bede 615
  - Aquila Romanus 7
  - Susenbrotus (1540) 14-15
  - Sherry (1550) 45
  - Peacham (1577) D3r
  - Fraunce (1588) 1.6
  - Puttenham (1589) 199
  - Day (1599) 80
silva_url: https://rhetoric.byu.edu/Figures/I/irony.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [irony, contrary, mockery, eironeia]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Irony

## What irony is
<!-- type: concept -->

Irony comes from the Greek *eironeia*, "feigned ignorance." Its Latin names include *illusio*, *dissimulatio* and *simulatio*, and Puttenham called it "the dry mock."

It says something that implies its contrary, often to mock or jest. Silva's example is Dogberry in *Much Ado About Nothing* condemning a villain to "everlasting redemption," a malapropism whose meaning is exactly reversed. Silva lists its kinds: [antiphrasis](antiphrasis.md), [paralipsis](paralipsis.md), [epitrope](../figures-of-pathos/epitrope.md), [sarcasmus](sarcasmus.md) and [mycterismus](mycterismus.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | i'-ron-ee |
| Greek | eironeia, ironia |
| Latin | illusio, dissimulatio, simulatio |
| English | the dry mock |
| Topic of invention | Contraries and contradictions, in [topics of invention](../topics-of-invention/topics-of-invention.md) |
| Related | [Antiphrasis](antiphrasis.md), [paralipsis](paralipsis.md), [sarcasmus](sarcasmus.md), [mycterismus](mycterismus.md), [epitrope](../figures-of-pathos/epitrope.md), [litotes](../figures-of-refutation/litotes.md), [asteismus](../figures-of-wordplay/asteismus.md) |

> [!note] For Lance
> Irony is one of Kenneth Burke's four master tropes, with metaphor, metonymy and synecdoche ([tropes of comparison](../figures-of-comparison/figures-of-comparison.md)).

## When it works and when it misfires
<!-- type: principle -->

Irony depends on a shared understanding of what the speaker really means. With an audience that shares it, irony builds solidarity. Without that understanding, it reads as sincere or as contempt.

Written irony lacks the voice cues that signal it in speech. In a team channel or an email that may be forwarded, assume some readers will miss it, and say the plain thing where it matters.

## Example: irony that does not travel
<!-- type: example -->

In a team channel, after the third reorganization in a year is announced, someone posts: "Great, another reorg." Colleagues read the irony at once. A new hire, two weeks in, reads it as approval and replies with enthusiasm.

Irony says something that implies its contrary. It depends on the audience knowing the speaker's real view, which colleagues do and the new hire does not. The team lead messages the new hire privately to explain, and posts a plain summary of what the reorg means for the team. Irony is efficient among insiders and confusing to everyone else.

## Machine rhetorics: irony in summaries
<!-- type: machine-rhetorics -->

Generated summaries of conversations sometimes report ironic remarks as sincere claims. When a summary of the thread above says "the team welcomed the reorganization," it has misread irony. A human reviewer should check summaries of emotional discussions.

**Claim:** Generated summaries of conversations sometimes report ironic remarks as sincere claims.

**Grounds:** When a summary reports a sentiment, it may have taken irony literally.

The block below applies irony inside a larger prompt that already states the task.

```markdown
## Principle: irony
When summarizing the conversation, flag any remark that may be ironic
and report it as uncertain.
- Quote the remark.
- Note the context that suggests irony.

## Reference: conversation
[Paste the conversation.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "irony," rhetoric.byu.edu. CC BY 3.0.
- Quintilian 9.2.45-51; Bede 615; Aquila Romanus 7 ("ironia," "simulatio"); Susenbrotus (1540) 14-15 ("illusio"); Sherry (1550) 45 ("dissimulatio"); Peacham (1577) D3r; Fraunce (1588) 1.6; Puttenham (1589) 199 ("the dry mock"); Day (1599) 80 (cited by Silva).
