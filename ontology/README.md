# Ontology

Two files describe how entries relate.

| File | Holds |
|---|---|
| `sets.yaml` | The trees of the collection, which sets exist, which are drafted or planned, and the ids of planned terms that entries already link to |
| `relations.yaml` | The relation vocabulary used in entry frontmatter, with inverses and mappings to SKOS, schema.org and OWL |

Only what the progymnasmata pilot needs is modeled in detail. Other trees are listed as planned so that links to them resolve and the linter can tell a planned term from a typo.

Entries are the source of truth for relations between terms. These files define the vocabulary and the tree structure; they do not repeat what entries say.
