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
| `kind_of` | no | Broader terms this one is a kind of: every X is also a Y | `skos:broader` |
| `precedes` / `follows` | if the set is ordered | Wiki link to the next and previous term | custom; see `ontology/relations.yaml` |
| `opposes` | no | Terms that do the contrary job | custom |
| `contrasts_with` | no | Terms easily confused with this one, separated by one nameable feature | custom |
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

**Figures.** Entries in a figures set add `groups` (one or more of the set's groups, such as `sound` or `word`) and leave `position`, `precedes` and `follows` empty, since figures are not a sequence. Synonyms share one entry: the other names go in `names`, and the set page says where each one points. The main entry takes the Greek name by default.

**Stubs.** Each alternate name that Silva Rhetoricae gives its own page also gets a stub: `kind: stub`, with `id`, `title`, `see` (one link to the main entry), `names`, `description`, `status`, `date_drafted`, and `silva_url` plus the attribution line. The body is two or three sentences saying what the name is and where the full entry lives. Stubs have no typed parts, are not set members and are not counted as entries. `_templates/stub.md` is the starting point.

## Parts

Parts appear in this order. A heading shows no information-type label. Its wording tells the reader what kind of part it is: "What the fable exercise is" reads as a definition, "How to retell a fable" as steps, "When it works and when it misfires" as guidance. The type stays machine-readable in a hidden marker on the line right after the heading, which the linter checks and a later export to RDF can read. Re-run the Decision Guide on every part.

| Part | Heading pattern | Hidden marker | Required |
|---|---|---|---|
| What it is | `## What the … is` | `<!-- type: concept -->` | yes |
| Names and place | `## Names and place in the sequence` (exercises) or `## Names and related figures` (figures) | `<!-- type: reference; part: names -->` | yes |
| How to do it | `## How to …` (figures: `## How to use …`) | `<!-- type: task -->` | yes for exercises; optional for other terms |
| When it works and when it misfires | `## When it works and when it misfires` | `<!-- type: principle -->` | yes |
| How it unfolds | `## How … unfolds` or similar | `<!-- type: process -->` | only when the term describes something a reader watches happen |
| Example | `## Example: …` | `<!-- type: example -->` | yes |
| Machine rhetorics | `## Machine rhetorics: …` | `<!-- type: machine-rhetorics -->` | yes |
| Sources | `## Sources` | `<!-- type: reference; part: sources -->` | yes |

Write the heading as a phrase a reader would recognize, specific to the term where it helps. Keep the marker exactly as shown, on its own line, directly under the heading.

**Example.** Examples come from professional and digital writing. A classical example from a primary source may be cited by name in the Sources part; it is not reproduced at length.

**Machine rhetorics.** This part says how the term bears on writing with and for AI systems. Statements about how AI systems behave are usually disputed, so they carry bold argument tags (**Claim:**, **Grounds:**, **Qualifier:**). Advice the reader can follow goes in a `> [!principle]` callout; a prompt pattern the reader can run goes in a `> [!task]` callout.

**Our reading.** Where the entry offers the collection's own interpretation rather than what a source says, open the sentence with "Our reading:".
