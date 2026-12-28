---
id: style
title: Style
kind: term
in_set: "[[canons-of-rhetoric]]"
names:
  greek: [lexis]
  latin: [elocutio]
  english: [style, expression]
description: "The canon concerned with the artful expression of ideas in language."
answers_question: "What is style in rhetoric, and why is it more than ornament?"
position: 3
part_of: ["[[canons-of-rhetoric]]"]
precedes: ["[[memory]]"]
follows: ["[[arrangement]]"]
opposes: []
prepares_for: []
employs: []
related: ["[[decorum]]", "[[content-and-form]]", "[[figures-of-repetition]]", "[[virtues-of-style]]", "[[levels-of-style]]", "[[qualities-of-style]]", "[[invention]]"]
domain: stable
status: draft
sources:
  - Aristotle, Rhetoric 3.1
  - Rhetorica ad Herennium 4
  - Cicero, De Inventione 1.7, 9
silva_url: https://rhetoric.byu.edu/Canons/Style.htm
attribution: "Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0."
keywords: [style, elocutio, virtues of style, levels of style, figures]
date_drafted: 2026-12-16
review_status: unreviewed
reviewed_on:
---

# Style

## What style is
<!-- type: concept -->

Style is *lexis* in Greek and *elocutio* in Latin, and it is also called expression.

It concerns how ideas are expressed. If [invention](invention.md) decides what to say, style decides how. Silva insists that style is not superficial: it is how ideas take shape in language and fit a context. To ornament (*ornare*, "to equip") meant to equip thoughts with suitable words, not to decorate them.

The tradition organizes style in four groupings: the [virtues of style](virtues-of-style.md), the three [levels of style](levels-of-style.md), the [qualities of style](qualities-of-style.md) and the figures of speech.

## Names and related terms
<!-- type: reference; part: names -->

| | |
|---|---|
| Greek | lexis |
| Latin | elocutio |
| English | style, expression |
| Related | [Decorum](../encompassing-terms/decorum.md), [content and form](../encompassing-terms/content-and-form.md), [figures of repetition](../figures-of-repetition/figures-of-repetition.md) |

## When it works and when it misfires
<!-- type: principle -->

Style serves purpose and audience. The same idea needs different language for a specialist and a newcomer. Style fails when it calls attention to itself at the expense of the reader, or when one register is used for everything.

In workplace writing one fact often goes out in several styles at once, to engineers, customers and managers. Decide for each reader what they will do with the fact, and keep the details that serve that action.

## Example: one fact in two styles
<!-- type: example -->

A storage service changes how it handles large uploads: requests over 10 MB now time out after 30 seconds. Two documents have to report the same fact.

For the engineering changelog: "Requests over 10 MB now time out after 30 seconds (previously 120). Clients should use the chunked upload endpoint for large files." For the customer status page: "Very large uploads may stop partway. If that happens, try a smaller file or a faster connection; our app now splits large files automatically."

Both are accurate and both are complete for their readers. The engineering version keeps the numbers and the endpoint, because developers will act on them. The customer version keeps the symptom and the remedy, because that is what a customer will see and do. Style here is the shape the fact takes to fit each reader.

## Machine rhetorics: moving away from the default
<!-- type: machine-rhetorics -->

A writer asks a model for the customer notice and gets: "We're excited to share an important update to enhance your upload experience!" The announcement buries the symptom and promises an enhancement the reader will experience as a failure. Telling the model what the reader will see and do, and what tone the moment calls for, moves the draft toward the second version above.

**Claim:** Generated prose has a recognizable default style, and much AI-assisted editing is the work of moving away from it.

**Grounds:** Lists of AI-writing tells (stock vocabulary, balanced triads, negative parallelisms) describe a style, and style-based revision, such as swapping in deliberate figures, is one response.

**Qualifier:** A style instruction works best with an example of the target style, not only adjectives.

The block below applies style inside a larger prompt that already states the task.

```markdown
## Principle: style
Write this for the reader named in the Reference section, in the style
that reader needs.
- Lead with what the reader will notice, then what to do.
- Keep the terms and numbers this reader will act on; leave out the
  rest.
- Match the tone to the news. No promotional language for a
  limitation.

## Reference: the reader and the fact
[Describe the reader, then state the fact exactly as engineering would.]
```

## Sources
<!-- type: reference; part: sources -->

- Silva Rhetoricae, "style," rhetoric.byu.edu. CC BY 3.0.
- Aristotle, *Rhetoric* 3.1; *Rhetorica ad Herennium* 4; Cicero, *De Inventione* 1.7, 9 (cited by Silva).
