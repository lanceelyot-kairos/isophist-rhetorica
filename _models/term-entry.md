# Model: term entry

One file per rhetorical term. The file name is the entry's `id` plus `.md`.

## Fields

| Field | Required | What it holds | Maps to |
|---|---|---|---|
| `id` | yes | Lowercase, hyphenated identifier, same as the file name. Prefix it only when the bare name would collide with another tree (`progymnasma-encomium` next to the figure `encomium`). | `@id` (minted from the base URI at export) |
| `title` | yes | Display name in English, sentence case | `name` |
| `kind` | yes | `term` | `@type: DefinedTerm` |
| `in_set` | yes | Wiki link to the set entry | `inDefinedTermSet` |
| `names` | yes | Map of `greek`, `latin`, `english` lists. Greek is transliterated. Leave a list empty rather than guess. | `alternateName`; the first Greek or Latin name is `termCode` |
| `description` | yes | One sentence in a reader's words, no jargon | `description` |
| `answers_question` | yes | The question a reader would type to find this entry | none yet; exported as a `Question` whose answer is the entry |
| `position` | if the set is ordered | Integer place in the sequence | `position` |
| `part_of` | yes | Wiki links to broader terms or sets this term is a part of | `isPartOf`; `skos:broader` |
| `precedes` / `follows` | if the set is ordered | Wiki link to the next and previous term | custom; see `ontology/relations.yaml` |
| `opposes` | no | Terms that do the contrary job | custom |
| `prepares_for` | no | Terms this one is practice for | custom |
| `employs` | no | Figures or techniques this term regularly uses | custom |
| `related` | no | Other related terms | `skos:related`; `mentions` |
| `domain` | yes | `stable` or `disputed` (the entry as a whole; parts may still carry argument tags) | none |
| `status` | yes | `idea`, `draft`, `review`, `ready`, `published`, `retired` | `creativeWorkStatus` |
| `sources` | yes | Primary and secondary sources, short form | `citation` |
| `silva_url` | if drawn from Silva | The Silva Rhetoricae page used | `isBasedOn` |
| `attribution` | if `silva_url` is set | The fixed credit line below | `creditText` |
| `keywords` | yes | Two to five plain keywords | `keywords` |
| `date_drafted` | yes | `YYYY-MM-DD` | `dateCreated` |

Fixed credit line for `attribution`:

> Adapted from Silva Rhetoricae by Gideon O. Burton, Brigham Young University (rhetoric.byu.edu), CC BY 3.0.

## Parts

Parts appear in this order. Each heading starts with its information type, then a colon and a plain label. Re-run the Decision Guide on every part.

| Part | Heading | Type | Required |
|---|---|---|---|
| What it is | `## Concept: …` | Concept | yes |
| Names and place | `## Reference: names and place` | Reference | yes |
| How to do it | `## Task: …` | Task | yes for exercises; optional for other terms |
| When it works and when it misfires | `## Principle: …` | Principle | yes |
| How it unfolds | `## Process: …` | Process | only when the term describes something a reader watches happen |
| Example | `## Example: …` | Illustration of the Task or Concept | yes |
| Machine rhetorics | `## Machine rhetorics: …` | Mixed; see below | yes |
| Sources | `## Reference: sources` | Reference | yes |

**Example.** Examples come from professional and digital writing. A classical example from a primary source may be cited by name in the Sources part; it is not reproduced at length.

**Machine rhetorics.** This part says how the term bears on writing with and for AI systems. Statements about how AI systems behave are usually disputed, so they carry bold argument tags (**Claim:**, **Grounds:**, **Qualifier:**). Advice the reader can follow goes in a `> [!principle]` callout; a prompt pattern the reader can run goes in a `> [!task]` callout.

**Our reading.** Where the entry offers the collection's own interpretation rather than what a source says, open the sentence with "Our reading:".
