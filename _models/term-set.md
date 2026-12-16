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

As in term entries, headings show no type label, and a hidden marker on the next line records the type.

| Part | Heading pattern | Hidden marker | Required |
|---|---|---|---|
| What the set is | `## What the … are` | `<!-- type: concept -->` | yes |
| Members | `## The … exercises` (a table) | `<!-- type: reference; part: members -->` | yes |
| How the set works | `## How the sequence builds` | `<!-- type: process -->` | if `ordered` is true |
| Using the set | `## Using the set today` | `<!-- type: principle -->` | yes |
| Machine rhetorics | `## Machine rhetorics: …` | `<!-- type: machine-rhetorics -->` | yes |
| Sources | `## Sources` | `<!-- type: reference; part: sources -->` | yes |
