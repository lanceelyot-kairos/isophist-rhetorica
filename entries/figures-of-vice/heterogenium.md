---
id: heterogenium
title: Heterogenium
kind: term
in_set: "[[figures-of-vice]]"
names:
  greek: [heterogenium]
  latin: []
  english: [changing the subject]
description: "Avoiding an issue by changing the subject to something different."
answers_question: "What is heterogenium?"
part_of: ["[[figures-of-vice]]"]
precedes: []
follows: []
opposes: []
prepares_for: []
employs: []
related: ["[[metastasis]]", "[[parecbasis]]", "[[digressio]]"]
domain: stable
status: draft
sources:
  - Silva Rhetoricae (no primary sources listed)
silva_url: https://rhetoric.byu.edu/Figures/H/heterogenium-V.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [heterogenium, changing the subject, deflection, red herring, vice]
date_drafted: 2026-12-17
review_status: unreviewed
reviewed_on:
---

# Heterogenium

## What heterogenium is
<!-- type: concept -->

Heterogenium comes from the Greek for "of another kind." In English it is called changing the subject.

It avoids an issue by changing the subject. Silva's example: asked whether a logging company endangered the spotted owl, a spokesperson answers, "I'll tell you what we've endangered: the unemployment rate in Oregon." It is sometimes considered a vice. It is close to the modern red herring, and differs from a [digressio](../figures-of-amplification/digressio.md), which leaves the subject openly and returns.

## Names and related figures
<!-- type: reference; part: names -->

| | |
|---|---|
| Pronunciation | he'-ter-o-gen'-i-um |
| Greek | heterogenium |
| Latin | None recorded |
| English | changing the subject |
| Related | [Metastasis](../figures-of-refutation/metastasis.md), [parecbasis](../figures-of-order/parecbasis.md), [digressio](../figures-of-amplification/digressio.md) |

## When it works and when it misfires
<!-- type: principle -->

Changing the subject can work for a moment by giving the audience something easier to think about. It fails once the audience notices the original question was not answered, and then it reads as evasion. The more attentive the audience, the sooner that happens.

In a client call or a written reply to a complaint, answer the question that was asked in the first sentence, even when the answer is uncomfortable. Other news can follow once the question has been answered.

## Example: answering a different question
<!-- type: example -->

On a client call, a vendor representative is asked why the last two updates broke the client's integration. The representative talks for three minutes about the roadmap's new features. The client hears that the question will not be answered.

Heterogenium avoids an issue by changing the subject. It rarely works on an attentive audience. The client's account lead sends a follow-up email that evening repeating the question in writing, and the vendor's engineering lead answers it the next day: the API had changed without a version bump. The client gets a commitment to versioning.

## Machine rhetorics: answering a nearby question
<!-- type: machine-rhetorics -->

Models sometimes answer a nearby, easier question than the one asked. A question about why something failed may get an answer about how it works. Checking whether the first sentence of the answer addresses the actual question catches most of these.

**Claim:** Models sometimes answer a nearby, easier question than the one asked.

**Grounds:** A model may produce related, available information when it lacks the specific answer.

The block below applies heterogenium inside a larger prompt that already states the task.

```markdown
## Principle: heterogenium
Answer the exact question in the Reference section in the first
sentence. If you do not know the answer, say so.
- Restate the question before answering.
- Do not substitute related information.

## Reference: question
[State the question exactly.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "heterogenium," rhetoric.byu.edu. CC BY 3.0.
- Silva lists no primary sources for heterogenium.
