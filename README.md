# Isophist Rhetorica

A structured knowledge base of rhetorical terms, built for people and for machines. Each term is a schema.org `DefinedTerm`, each group of terms is a `DefinedTermSet`, and every entry is split into chunks typed by information type (Concept, Reference, Principle, Process, Task). Headings read naturally; the type sits in a hidden marker under each one. The aim is a clean path from Markdown files today to an ontology and a knowledge graph later, without a rebuild.

The first tree in the collection is the progymnasmata, the fourteen graded composition exercises of classical and Renaissance schooling. Other trees (canons, appeals, branches of oratory, stasis, figures by kind) come later.

## What makes it more than a glossary

- **Typed chunks.** Each entry answers separate reader needs in separate parts: what the term is, the exact names and sources, how to do it, and when it works.
- **A machine rhetorics layer.** Each entry says how the term bears on writing with and for AI systems, following Lance Cummings's work on machine rhetorics.
- **New examples.** Examples come from professional and digital writing. Classical examples are cited, not copied.
- **An ontology.** Relations between terms (part of, precedes, related to, opposes) live in frontmatter and in `ontology/`, so they can be exported to SKOS or RDF.

## How it is organized

| Path | Holds |
|---|---|
| `entries/` | One Markdown file per term, grouped by tree |
| `ontology/` | Term sets, classes and the relation vocabulary |
| `_models/` | Content models: the fields and parts each kind of entry carries |
| `_templates/` | Blank entries that follow the models |
| `_tools/` | `schema.yaml`, a linter and the index builder |
| `index.md` | Home page: table of contents (generated block) and context |
| `information-types.md` | How the collection uses information types |
| `_config.yml` | GitHub Pages settings; keeps agent docs off the site |
| `AGENTS.md` | Rules for AI agents working in this repository |

## Sources and attribution

This collection draws on *Silva Rhetoricae* by Gideon O. Burton, Brigham Young University ([rhetoric.byu.edu](https://rhetoric.byu.edu)), which is licensed under a [Creative Commons Attribution 3.0 License](https://creativecommons.org/licenses/by/3.0/). Silva Rhetoricae served as a map of terms and a source of names, structure and primary-source citations. The prose here is rewritten, and each entry that draws on Silva names the page it used. Primary sources (Aphthonius, Hermogenes, Theon, Quintilian and others) are cited in each entry.

Silva Rhetoricae is not affiliated with this project, and nothing here implies its endorsement.

## License

The written content (the entries, the ontology files, the home page and the other Markdown pages) is licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/); the full text is in [LICENSE](LICENSE). Anyone may share and adapt it, commercially or not, if they credit this collection, link to the license and say what they changed.

The scripts in `_tools/` are licensed under the [MIT License](_tools/LICENSE).

Material adapted from Silva Rhetoricae also stays under its own CC BY 3.0 terms. When you reuse an entry, credit both this collection and Silva Rhetoricae; each entry's `attribution` field and Sources section give the Silva credit to keep. A suggested credit line: "Adapted from Isophist Rhetorica (CC BY 4.0), which adapts Silva Rhetoricae by Gideon O. Burton (CC BY 3.0)."
