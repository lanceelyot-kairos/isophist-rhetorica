# Content models

A content model is the set of fields and labeled parts that travel together for one kind of entry. Every entry follows exactly one model. To add a model or a field, propose it to Lance first.

| Model | For | Schema.org type |
|---|---|---|
| [term-entry](term-entry.md) | A single rhetorical term: an exercise, a figure, a part of an oration | `DefinedTerm` |
| [term-set](term-set.md) | A tree or grouping of terms, such as the progymnasmata | `DefinedTermSet` |

The machine-checkable version of these models is `_tools/schema.yaml`. When the two disagree, fix one of them in the same commit.
