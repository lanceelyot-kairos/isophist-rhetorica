# Handoff

Current state, for whoever picks up the work next.

## State (2026-12-16)
- Repository structure and agent docs created.
- Progymnasmata pilot drafted: the set entry plus all 14 exercise entries in `entries/progymnasmata/`, status draft. Lint passes with 0 errors; the 61 warnings are links to planned entries not yet written. home-page contents block built.
- Home page `index.md` is now the table of contents plus context; progymnasmata has its own page (the set entry); `information-types.md` added; type labels removed from headings in favor of hidden markers (2026-12-16, Lance's request).
- `_config.yml` added for GitHub Pages (2026-12-16). Pages is not turned on; that is Lance's step. Entries still use Obsidian `[[wikilinks]]`, which Pages shows as plain text.
- Source pages fetched from Silva Rhetoricae with a plain script; raw HTML kept outside the repository.
- Figures of repetition drafted (2026-12-16, Lance's request): the set page plus 38 figure entries in `entries/figures-of-repetition/`, from Silva's 42 linked names. Four synonym pairs merged (adnominatio into polyptoton, antistasis into antanaclasis, palilogia into epizeuxis, expolitio into exergasia); disjunctio is filed under diazeugma. Commoratio and epimone kept separate. Lance confirmed the merges and asked for stubs and Greek-first naming (2026-12-16); five stub pages added. Lint 0 errors.
- Second batch (2026-12-16, Lance: "get everything into GitHub, edit later"): 50 entries and 3 stubs. Encompassing terms (set + 5), persuasive appeals (set + 3), branches of oratory (set + 3), canons of rhetoric (set + 5 canons + stasis), parts of an oration (set + 6), figures of summary (set + 5), figures of refutation (set + 15). Entries are leaner than the pilot. Lint 0 errors; 104 entries, 8 stubs.
- Defaults chosen without asking, open to Lance's review: stasis sits in the canons set as part of invention; egersis used over the Latin excitatio (Greek-first), with a stub; expeditio merged into apophasis (Silva's cross-reference), and the modern "mention by not mentioning" sense of apophasis left for paralipsis; synathroesmus kept apart from accumulatio; accumulatio keeps its Latin headword (Silva gives no Greek synonym of its own); epanodos stays in the repetition set and is listed on the summary set page.
- Remaining after batch 2: 362 of Silva's 426 figure pages, plus roughly 60 non-figure pages (topics of invention, style subdivisions, pedagogy, rhetorical ability, categories of change). Generator for any set: /home/claude/scripts/figs/gen2.py (outside the repo; ephemeral).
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
- Whether to convert `[[wikilinks]]` to Markdown links for GitHub Pages (asked, unanswered).
- No other tree starts until he says so.
