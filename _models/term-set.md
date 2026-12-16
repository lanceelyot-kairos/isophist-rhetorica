# Model: term set

One file per tree or grouping of terms. It lives in the tree's folder and its `id` is the tree's id.

## Fields

Same as the term entry, with these differences:

| Field | Difference |
|---|---|
| `kind` | `set` (`@type: DefinedTermSet`) |
| `in_set` | Not used |
| `ordered` | `true` if members form a sequence |
| `members` | Wiki links to member terms, in order if `ordered` is true (`hasDefinedTerm`) |
| `position`, `precedes`, `follows` | Not used |

## Parts

| Part | Heading | Type | Required |
|---|---|---|---|
| What the set is | `## Concept: …` | Concept | yes |
| Members | `## Reference: members` | Reference (table) | yes |
| How the set works | `## Process: …` | Process | if `ordered` is true |
| Using the set | `## Principle: …` | Principle | yes |
| Machine rhetorics | `## Machine rhetorics: …` | Mixed | yes |
| Sources | `## Reference: sources` | Reference | yes |
