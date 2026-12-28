---
id: topic-definition
title: Topic of definition
kind: term
in_set: "[[topics-of-invention]]"
names:
  greek: []
  latin: [definitio, genus et species]
  english: [definition, genus and species]
description: "Finding arguments by placing something in the larger class it belongs to and comparing it with other members."
answers_question: "How does the topic of definition generate arguments?"
part_of: ["[[topics-of-invention]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[topic-division]]", "[[stasis]]", "[[horismus]]", "[[systrophe]]", "[[periphrasis]]", "[[synecdoche]]"]
domain: stable
status: draft
sources:
  - Cicero, Topica 3.13-14, 5.26-7.32, 9.39-40
  - Suarez 11r-13r
silva_url: https://rhetoric.byu.edu/Canons/Invention/topics_of_invention/Definition.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [definition, genus, species, classification, stasis]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Topic of definition

## What the topic of definition is
<!-- type: concept -->

The topic of definition is called definitio in Latin. Genus and species, *genus et species*, is sometimes treated as part of it and sometimes as another name for it.

It invites a speaker to consider the larger group a thing belongs to, often to bring out its likeness to or difference from other members. Genus and species identifies a thing as one of a class (the genus) that shares the class's properties. Definition is closely related to [topic of division](topic-division.md) and is used in [stasis](../canons-of-rhetoric/stasis.md) to settle what kind of act is in dispute.

Silva gives two examples. In one, a woman accused of not being Christian answers that she believes in and follows the teachings of Jesus, and asks what Christian means if not that. The other is "Like other crimes against society, littering should be strongly punished."

## Names, subtopics and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | None recorded |
| Latin | definitio, genus et species |
| English | definition, genus and species |
| Subtopics | Genus and species |
| Related figures | [Figures of definition](../figures-of-definition/figures-of-definition.md), [horismus](../figures-of-definition/horismus.md), [systrophe](../figures-of-definition/systrophe.md), [periphrasis](../figures-of-definition/periphrasis.md), [epanorthosis](../figures-of-pathos/epanorthosis.md), [synecdoche](../figures-of-comparison/synecdoche.md) |
| Related | [Topic of division](topic-division.md), [stasis](../canons-of-rhetoric/stasis.md), [horismus](../figures-of-definition/horismus.md), [systrophe](../figures-of-definition/systrophe.md), [periphrasis](../figures-of-definition/periphrasis.md), [synecdoche](../figures-of-comparison/synecdoche.md) |

## How to use the topic to find arguments
<!-- type: task -->

1. Name the class the subject belongs to.
2. List what members of that class share, and decide which shared properties help your case.
3. Ask how the subject differs from other members, and whether the difference matters.
4. If the definition is disputed, argue for your definition before arguing from it.

## When the topic helps and when it misleads
<!-- type: principle -->

Whoever sets the definition often wins the argument, since the conclusion follows from the class. Definitions persuade when the audience accepts the class and fail when the subject's differences from the class matter more than its likeness. The topic misfires when a speaker stretches a class to fit the case and the audience sees the stretch.

In workplace writing definitions decide versioning rules, policy coverage and what counts as an incident. When a definition is in dispute, settle it in writing before arguing from it.

## Example: arguing from the class
<!-- type: example -->

In an API review, an engineer argues: "This is a breaking change, like every change that removes a public field, so it needs a major version." The argument moves from the class, changes that remove public fields, to the case, and the class carries a rule: breaking changes need major versions.

The topic of definition considers the larger group a thing belongs to. Here the definition does the work. Once the change is classified, the versioning rule follows without further debate.

Someone asks whether the field was really public. The docs show it was, and the major version is approved.

## Machine rhetorics: definitions in prompts
<!-- type: machine-rhetorics -->

Definitions supplied in a prompt shape a model's output more than almost any other instruction. If the prompt defines "breaking change," the model will classify changes by that definition. If it does not, the model will use a general sense that may not match the team's rule.

**Claim:** Definitions supplied in a prompt shape a model's output more than almost any other instruction.

**Grounds:** If the prompt defines a key term, the model classifies by that definition. Otherwise it uses a general sense.

The block below applies topic of definition inside a larger prompt that already states the task.

```markdown
## Principle: topic of definition
Classify each item in the Reference section using the definition
given, then state the rule that follows.
- Quote the definition.
- Say which class each item belongs to and why.

## Reference: definition and items
[Give the definition, the rule for the class and the items to classify.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "Definition," rhetoric.byu.edu. CC BY 3.0.
- Cicero, *Topica* 3.13-14, 5.26-7.32, 9.39-40; Suarez 11r-13r (cited by Silva).
