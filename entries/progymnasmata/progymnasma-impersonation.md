---
id: progymnasma-impersonation
title: Impersonation
kind: term
in_set: "[[progymnasmata]]"
names:
  greek: [ethopoeia, prosopopoeia]
  latin: [adlocutio]
  english: [impersonation, characterization, speech in character]
description: The eleventh progymnasma, in which a student writes a speech for a real or imagined person in a given situation, fitted to that person's character.
answers_question: How did students write in another person's voice, and what did they have to fit the speech to?
position: 11
part_of: ["[[progymnasmata]]"]
precedes: ["[[progymnasma-description]]"]
follows: ["[[progymnasma-comparison]]"]
opposes: []
prepares_for: ["[[declamation]]"]
employs: ["[[ethopoeia]]", "[[prosopopoeia]]", "[[sermocinatio]]"]
related: ["[[ethos]]", "[[pathos]]", "[[imitation]]", "[[ethopoeia]]", "[[prosopopoeia]]", "[[decorum]]"]
domain: stable
status: draft
sources:
  - Aphthonius, Progymnasmata, on ethopoeia
  - Hermogenes (attributed), Progymnasmata, on ethopoeia
silva_url: https://rhetoric.byu.edu/Pedagogy/Progymnasmata/Impersonation.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [impersonation, ethopoeia, prosopopoeia, character, voice, persona]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Impersonation

## What the impersonation exercise is
<!-- type: concept -->

Impersonation is [*ethopoeia*](../figures-of-description/ethopoeia.md) in Greek, a name that means making character, and *adlocutio* in Priscian's Latin. By some accounts it is called [*prosopopoeia*](../figures-of-comparison/prosopopoeia.md) when the speech is given to the dead, objects or abstractions.

It asks the student to write what a particular person would say in a particular situation. The speech has to sound like the speaker. Silva compares it to the modern dramatic monologue. The speaker might be historical, legendary or invented, living or dead.

This is the first exercise that is dramatic in form. Until now the student spoke as themselves about a subject. Here they speak as someone else, so they have to judge what that person knows, wants and feels at that moment.

## Names and place in the sequence
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | ethopoeia; prosopopoeia (for speech given to the dead, objects or abstractions, by some accounts) |
| Latin | adlocutio (Priscian) |
| Set and position | [Progymnasmata](progymnasmata.md), 11 of 14 |
| Previous and next | [Comparison](progymnasma-comparison.md), [description](progymnasma-description.md) |
| Style qualities to fit | clarity, conciseness, floridity, lack of finish, absence of figures |
| Time frame | past, present, future |
| Classical example | Hercules answering Eurystheus when given his labors (Aphthonius) |

> [!note] For Lance
> The handbooks do not agree on where ethopoeia ends and prosopopoeia begins. I put both names on this entry and left the distinction to the figure entries, [ethopoeia](../figures-of-description/ethopoeia.md) and [prosopopoeia](../figures-of-comparison/prosopopoeia.md), when they are written.

## How to write a speech in character
<!-- type: task -->

1. Choose the speaker and the situation.
2. Decide what the speaker would feel and want at that moment.
3. Write the speech in direct speech, in the first person.
4. Fit the style to the speaker: clear or ornate, brief or full, polished or rough.
5. Move through time: the present situation, what led to it, and what the speaker expects next.

## When it works and when it misfires
<!-- type: principle -->

Impersonation works when the speech could only come from that speaker. If the words would fit anyone in the same situation, the writer has described the situation, not the character.

The style list matters. A plain-spoken character given ornate sentences breaks the illusion, so restraint can be the right choice. The exercise trained judgment about [decorum](../encompassing-terms/decorum.md), fitting words to speaker and moment.

## Example: a support engineer at 2 a.m.
<!-- type: example -->

Speaker and situation: an on-call engineer writing to the team after a night spent restoring a failed service.

"It's back up. I'm not going to pretend that was fun. We lost about two hours of writes before the failover caught it, and I've listed every affected account in the ticket. What got us was the certificate nobody owned; we've all walked past that warning for months. I'm going to sleep. In the morning I'd like us to decide who owns it, and then I never want to talk about it again."

The speech is plain, short and a little rough, which fits the speaker and the hour. It moves from present to past to future.

## Machine rhetorics: personas and system prompts
<!-- type: machine-rhetorics -->

A support team writes a system prompt: "You are a friendly, helpful support assistant." The replies sound like every other assistant. The team rewrites it as an impersonation exercise: who the speaker is, what situation they are in, what they feel and what they would never say. The new replies have a recognizable voice and stop promising things the team cannot deliver.

**Claim:** Writing a persona or system prompt for a language model is a form of ethopoeia: the writer specifies a character so that generated speech fits it.

**Grounds:** System prompts commonly describe who the model should speak as, its knowledge, its tone and its limits. The ancient exercise names the same variables: speaker, situation, emotion, style and time frame.

The block below applies impersonation inside a larger prompt that already states the task.

```markdown
## Principle: impersonation
Write what the person in the Reference section would say in the
situation given, in their voice.
- Move through past, present and future: what happened, how it is now,
  what comes next.
- Use the speaker's own habits of speech.
- Do not have the speaker say anything the Reference section rules
  out.

## Reference: speaker and situation
[Describe the speaker, their situation, how they feel and what they would never say.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Progymnasmata: impersonation," rhetoric.byu.edu. CC BY 3.0.
- Aphthonius and Hermogenes, *Progymnasmata*, on ethopoeia. Translation in Kennedy, *Progymnasmata* (2003).
