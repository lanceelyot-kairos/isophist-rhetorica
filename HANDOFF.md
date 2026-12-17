# Handoff

Current state, for whoever picks up the work next.

## State (2026-12-17)
- Repository structure and agent docs created.
- Progymnasmata pilot drafted: the set entry plus all 14 exercise entries in `entries/progymnasmata/`, status draft. Lint passes with 0 errors; the 61 warnings are links to planned entries not yet written. home-page contents block built.
- Home page `index.md` is now the table of contents plus context; progymnasmata has its own page (the set entry); `information-types.md` added; type labels removed from headings in favor of hidden markers (2026-12-16, Lance's request).
- `_config.yml` added for GitHub Pages (2026-12-16). Pages is not turned on; that is Lance's step. Entries still use Obsidian `[[wikilinks]]`, which Pages shows as plain text.
- Source pages fetched from Silva Rhetoricae with a plain script; raw HTML kept outside the repository.
- Figures of repetition drafted (2026-12-16, Lance's request): the set page plus 38 figure entries in `entries/figures-of-repetition/`, from Silva's 42 linked names. Four synonym pairs merged (adnominatio into polyptoton, antistasis into antanaclasis, palilogia into epizeuxis, expolitio into exergasia); disjunctio is filed under diazeugma. Commoratio and epimone kept separate. Lance confirmed the merges and asked for stubs and Greek-first naming (2026-12-16); five stub pages added. Lint 0 errors.
- Second batch (2026-12-16, Lance: "get everything into GitHub, edit later"): 50 entries and 3 stubs. Encompassing terms (set + 5), persuasive appeals (set + 3), branches of oratory (set + 3), canons of rhetoric (set + 5 canons + stasis), parts of an oration (set + 6), figures of summary (set + 5), figures of refutation (set + 15). Entries are leaner than the pilot. Lint 0 errors; 104 entries, 8 stubs.
- Defaults chosen without asking, open to Lance's review: stasis sits in the canons set as part of invention; egersis used over the Latin excitatio (Greek-first), with a stub; expeditio merged into apophasis (Silva's cross-reference), and the modern "mention by not mentioning" sense of apophasis left for paralipsis; synathroesmus kept apart from accumulatio; accumulatio keeps its Latin headword (Silva gives no Greek synonym of its own); epanodos stays in the repetition set and is listed on the summary set page.
- Third batch (2026-12-17, Lance: "Same depth. One batch at a time."): 52 entries and 2 stubs. Figures of description (set + 18, hypotyposis stub), figures of reasoning (set + 10), figures of pathos (set + 21, descriptio stub). Lint 0 errors; 156 entries, 10 stubs.
- Batch 3 defaults, open to Lance's review: hypotyposis and descriptio are stubs under enargia (Silva calls both synonyms); the entry id is ekphrasis (the spelling the progymnasmata already linked), with Silva's ecphrasis listed as a name; ratiocinatio kept separate from aetiologia, and congeries kept separate from synathroesmus, though Silva says each overlaps; Latin headwords kept where Silva gives no Greek (effictio, contrarium, dirimens copulatio, exuscitatio, adhortatio, inter se pugnantia, ominatio, perclusio); kinds of enargia carry part_of both their set and enargia; figures Silva files in several groups are written once and listed on the other set pages.
- Fourth batch (2026-12-17, Lance: "Start batch 4"): 47 entries and 3 stubs. Seven sets: amplification (set + 11), balance (set + 2), parallelism (set + 3), sound (set + 1), definition (set + 4), division (set + 13), interruption (set + 6). Stubs: correctio under epanorthosis, circumlocution under periphrasis, tapinosis under meiosis. Lint 0 errors; 203 entries, 13 stubs.
- Batch 4 defaults, open to Lance's review: periphrasis is the entry (Greek-first) though Silva files it as circumlocution; tapinosis is a stub because Silva calls it equivalent to meiosis; the entry id in-utramque-partem keeps the standard Latin the progymnasmata linked, with Silva's "in utrumque partes" as a name; sermocinatio is kept under its Latin name with dialogismus listed, pending a possible merge; Latin headwords kept where Silva gives no Greek (digressio, enumeratio, sermocinatio, distributio, appositio); the zeugma figures and hendiadys are filed under division because their own Silva pages point there, though the division group page does not list them; tmesis is filed under interruption; zeugma now records diazeugma and hypozeuxis as opposites to match the batch 1 entries. Silva's "of order" group page returned 404 and Schemes of Omission and Overstatement had no figure links.
- Fifth batch (2026-12-17, Lance: "Start batch 5"): 44 entries and 2 stubs. Seven sets: order (set + 13), omission (set + 3), grammar (set + 4), tropes of comparison (set + 5), tropes of substitution (set + 2), wordplay (set + 2), semantic inversions (set + 8). Stubs: personification under prosopopoeia, rhetorical-question under erotema. Lint 0 errors; 247 entries, 15 stubs.
- Batch 5 defaults, open to Lance's review: prosopopoeia is the entry (Greek-first) though Silva files the figure as personification; antonomasia and parecbasis keep their own entries though Silva equates them with periphrasis and digressio; chiasmus and antimetabole stay separate, as Silva separates them; solecism keeps its English form as id; sarcasmus uses the classical name (Silva's page says sarcasm); the comparison set takes Silva's Tropes page category "reference to one thing as another" and its title is ours; irony's sub-figures (antiphrasis, paralipsis, sarcasmus, mycterismus) are filed with the semantic inversions.
- Remaining after batch 5: about 233 of Silva's 426 figure pages, plus roughly 60 non-figure pages, about 6 batches. Next: groups of ethos, place, time, rhythm, vices, Gorgianic figures, then the ungrouped figures alphabetically. Stop after each batch for Lance's go.
- Remaining after batch 4 (superseded): about 272 of Silva's 426 figure pages, plus roughly 60 non-figure pages. Next groups: omission, order, substitution, wordplay, vices and the remaining ungrouped figures. Stop after each batch for Lance's go.
- Remaining after batch 3 (superseded): 312 of Silva's 426 figure pages, plus roughly 60 non-figure pages. Next figure groups in Silva's list: amplification, balance, definition, division, interruption, omission, order, parallelism, sound, substitution, wordplay, vices, and others. Stop after each batch for Lance's go.
- Remaining after batch 2 (superseded): 362 of Silva's 426 figure pages, plus roughly 60 non-figure pages (topics of invention, style subdivisions, pedagogy, rhetorical ability, categories of change). Generator for any set: /home/claude/scripts/figs/gen2.py (outside the repo; ephemeral).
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
