# Handoff

Current state, for whoever picks up the work next.

## State (2026-12-16)
- Repository structure and agent docs created.
- Progymnasmata pilot drafted: the set entry plus all 14 exercise entries in `entries/progymnasmata/`, status draft. Lint passes with 0 errors; the 61 warnings are links to planned entries not yet written. home-page contents block built.
- Home page `index.md` is now the table of contents plus context; progymnasmata has its own page (the set entry); `information-types.md` added; type labels removed from headings in favor of hidden markers (2026-12-16, Lance's request).
- `_config.yml` added for GitHub Pages (2026-12-16). Pages is not turned on; that is Lance's step. Entries still use Obsidian `[[wikilinks]]`, which Pages shows as plain text.
- Source pages fetched from Silva Rhetoricae with a plain script; raw HTML kept outside the repository.
- Figures of repetition drafted (2026-12-16, Lance's request): the set page plus 38 figure entries in `entries/figures-of-repetition/`, from Silva's 42 linked names. Four synonym pairs merged (adnominatio into polyptoton, antistasis into antanaclasis, palilogia into epizeuxis, expolitio into exergasia); disjunctio is filed under diazeugma. Commoratio and epimone kept separate. Lance confirmed the merges and asked for stubs and Greek-first naming (2026-12-16); five stub pages added. Lint 0 errors.
- Every entry has `> [!note] For Lance` callouts where a decision or check is his. Search for "For Lance" to find them.

## Decisions so far
- Formal knowledge base, separate from kb2, aimed at an ontology and a knowledge graph (Lance, 2026-12-16).
- Terms are schema.org `DefinedTerm`; trees are `DefinedTermSet` (Lance approved the direction, 2026-12-16).
- Parts inside an entry are typed with the five information types; disputed content uses argument-role tags (2026-12-16).
- Silva Rhetoricae is a credited source, rewritten, never copied (Lance, 2026-12-16).

## Waiting on Lance
- License choice.
- Review of the content model and the pilot entries.
- Field names, and the `progymnasma-` id prefix used to avoid clashes with future figure entries (encomium, proverb, ekphrasis).
- The relation set in `ontology/relations.yaml`.
- Whether Example stays as its own part outside the five information types.
- The Latin names (from Priscian) in the set entry.
- Names that break the Greek-first rule (Latin or English main entries) in the figures of repetition: his call.
- Whether to convert `[[wikilinks]]` to Markdown links for GitHub Pages (asked, unanswered).
- No other tree starts until he says so.
