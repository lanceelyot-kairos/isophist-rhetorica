---
id: sermocinatio
title: Sermocinatio
kind: term
in_set: "[[figures-of-amplification]]"
names:
  greek: [dialogismus]
  latin: [sermocinatio]
  english: [dialogue, imagined speech]
description: "Speaking in the first person for someone else, in language fitting that person's character and the speaker's purpose."
answers_question: "What is sermocinatio, and how does it relate to impersonation and prosopopoeia?"
part_of: ["[[figures-of-amplification]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[ethopoeia]]", "[[prosopopoeia]]", "[[narratio]]", "[[progymnasma-impersonation]]"]
domain: stable
status: draft
sources:
  - Rhetorica ad Herennium 4.52.65
  - Peacham (1577) O3v
  - Day (1599) 97
silva_url: https://rhetoric.byu.edu/Figures/S/sermocinatio.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [sermocinatio, dialogismus, dialogue, voice, impersonation]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Sermocinatio

## What sermocinatio is
<!-- type: concept -->

Sermocinatio comes from the Latin for "conversation." Its Greek name is *dialogismus*, and in English it is called dialogue or imagined speech.

It speaks in the first person for someone else, giving them words that fit their character and the speaker's purpose. It can extend to a whole dramatized scene with several voices. Silva's example, from the *Rhetorica ad Herennium*, acts out a soldier breaking into a house and the wife pleading with him. In oratory it blended readily with the [narratio](../parts-of-an-oration/narratio.md).

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | ser-mo-ci-na'-ti-o |
| Greek | dialogismus |
| Latin | sermocinatio |
| English | dialogue, imagined speech |
| Related | [Ethopoeia](../figures-of-description/ethopoeia.md), [prosopopoeia](../figures-of-comparison/prosopopoeia.md), [narratio](../parts-of-an-oration/narratio.md), [impersonation](../progymnasmata/progymnasma-impersonation.md) |

> [!note] For Lance
> Sermocinatio keeps its Latin headword because the progymnasmata entries already link it and Silva files the definition here. Day gives dialogismus as a Greek name, and Silva has a separate dialogismus page not yet read. A later batch may merge them under dialogismus with a stub.

## When it works and when it misfires
<!-- type: principle -->

Putting words in someone's mouth makes a scene vivid and lets the audience hear a position as its holder would say it. It persuades when the words are plausible for that person, and it damages [ethos](../persuasive-appeals/ethos.md) when it caricatures an opponent. It also misleads when imagined words are taken for a real quotation.

In user stories, personas and case studies, build the voice from what real people said in interviews, and label any invented speech as imagined. Let the details in the voice carry the constraints the team needs to see.

## Example: a requirement in the user's voice
<!-- type: example -->

A product team designing a hospital scheduling app writes its user stories in sermocinatio: "As a night-shift nurse, I need to see tomorrow's schedule in one tap, because I check it between patients with gloves on." The requirement is spoken in the user's voice, with words that fit that person's situation.

The voice does work a feature spec would not. "One tap" and "gloves on" carry constraints, large targets and no typing, that a line like "schedule view should be accessible" would lose. The team builds the stories from interviews with twelve nurses, so the voices are grounded in what real people said. When a developer proposes a swipe gesture, someone reads the story aloud, and the gesture is dropped.

## Machine rhetorics: imagined voices
<!-- type: machine-rhetorics -->

Models are fluent at writing in imagined voices, which is useful for drafting user stories and dialogue. The risk comes when the voice belongs to a real person or group: imagined speech can be taken as a quotation. Sermocinatio should be grounded in what people actually said, or clearly labeled as imagined.

**Claim:** Models are fluent at sermocinatio, which is useful for drafting dialogue and user stories and risky when the voice belongs to a real person.

**Grounds:** Imagined speech attributed to a real person or group can be taken as quotation, so it should be labeled as imagined.

The block below applies sermocinatio inside a larger prompt that already states the task.

```markdown
## Principle: sermocinatio
Write the requirement in the first-person voice of the user described
in the Reference section.
- Use only needs and constraints that appear in the research notes.
- Keep the user's own words where possible.
- Do not attribute the words to a named real person.

## Reference: research notes
[Paste interview notes or observations about the user.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "sermocinatio," rhetoric.byu.edu. CC BY 3.0.
- *Rhetorica ad Herennium* 4.52.65; Peacham (1577) O3v; Day (1599) 97 ("dialogismus," "sermocinatio") (cited by Silva).
