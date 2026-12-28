# AGENTS.md

Instructions for any AI agent working in this repository. Read this file first, then `STYLE.md`, `HANDOFF.md` and the newest lines of `log.md`.

> **Two warnings before anything else.**
> 1. **Wait for Lance's say before every next stage.** Propose, show, stop. Finishing one tree is not permission to start the next.
> 2. **Never start a large, parallel or costly job without asking.** That means crawls, bulk fetches, many subagents or browser automation. Ask first, give the rough size, and offer a small trial batch.

<!-- CONCEPT -->
## What this repository is

Isophist Rhetorica is Lance Cummings's structured knowledge base of rhetorical terms. It is a formal collection, separate from his kb2 vault, built so that it can become an ontology and then a knowledge graph. Each term is a schema.org `DefinedTerm` inside a `DefinedTermSet`, and each entry is divided into chunks typed by information type.

The audience is students, teachers and writers who want the classical vocabulary in a usable form, and AI systems that retrieve from it. Agents are here to draft and maintain entries, keep the ontology consistent and run the checks. Lance decides what goes in and when.

It is not a copy of *Silva Rhetoricae*. Silva is a source: credited, mined for structure, names and citations, and rewritten.

The repository is public on GitHub only if Lance makes it so. Write every entry as if a stranger will read it.

<!-- REFERENCE -->
## What's here

| Folder or file | Holds | Notes |
|---|---|---|
| `entries/<tree>/` | One entry per term, plus one set entry per tree | Filenames are the entry `id` |
| `ontology/` | `sets.yaml` (term sets and trees), `relations.yaml` (relation vocabulary and mappings) | Edit by hand; the linter checks entries against it |
| `_models/` | Content models: required fields and parts for each kind of entry | `_models/README.md` lists them |
| `_templates/` | Blank entries that follow the models | Copy, never edit in place |
| `_tools/` | `schema.yaml`, `lint.py`, `build_index.py`, `wikilinks_to_md.py` | Python 3 with PyYAML |
| `index.md` | Home page: table of contents plus context | Edit by hand, except the contents block, which `build_index.py` writes |
| `information-types.md` | Public page explaining how the collection uses information types | Edit by hand; keep in step with `_models/` |
| `_config.yml` | GitHub Pages settings and exclude list | Add any new agent or tooling file at the root to `exclude` |
| `STYLE.md` | How entries are written: sentences, openings, paragraphs, names, links, examples, sources | Every entry edit and every review follows it |
| `TASKS.md` | Open work, in Lance's order | |
| `HANDOFF.md` | Current state and decisions so far | Update at the end of each session |
| `log.md` | Append-only, one line per operation | Newest at the bottom |
| `review-log/` | One file per review day, `YYYY-MM-DD.md`: entry reviewed, flags, Lance's decisions, lead, status | Whoever applies a review's changes updates that day's file |
| `_archive/` | Retired files | Nothing is deleted outright |

Entry format: YAML frontmatter as defined in `_models/term-entry.md`, then typed parts. Headings show no type label; their wording signals the type ("What the fable exercise is", "How to retell a fable"). The type is recorded in a hidden marker on the line under each heading, such as `<!-- type: concept -->`. Information types label parts, never whole files.

Skills Lance uses elsewhere that apply here, when the agent has them:

| Skill | What it does | Use when |
|---|---|---|
| `ai-slop-check` | Flags AI-sounding patterns in prose | Before committing any new entry prose |
| `figure-swap` | Proposes rhetorical figures to replace flagged passages | After a slop check flags a passage |

<!-- PRINCIPLE -->
## Standing rules

**Wait for Lance's say before every next stage.**
(Added 2026-12-16, at the start of the progymnasmata pilot.) He reviews each stage before the next begins. When a stage is done, report and stop.

**Ask before any large, parallel or costly job, with its rough size, and offer a trial batch.**
(Added 2026-12-16, after a November 2026 attempt to copy Silva Rhetoricae ran five parallel browser agents, used up his credits and saved nothing.) Save partial work to the repository as you go, so nothing is lost if a job stops.

**Fetch source pages with a plain script, one page at a time, with a short delay. Keep raw HTML out of the repository.**
(Added 2026-12-16.) Only fetch the pages the current stage needs. No mirrors, caches or archives.

**Rewrite, never copy. Credit Silva Rhetoricae on every entry that draws on it.**
(Added 2026-12-16, after Lance said he wants his own resource, not a copy.) Short quotations are allowed when marked as quotations and cited. Silva's own examples are cited, not reproduced. Each entry carries `silva_url` and the attribution line from `_models/term-entry.md`.

**Re-run the Information Type Decision Guide on every part. One part does one job for one reader need.**
(Added 2026-12-16.) If a part fits two types, split it. Never carry a type over from a source.

**Tag disputed content with argument roles.**
(Added 2026-12-16.) A sentence that asserts what is true, good or coming, which a reasonable reader could dispute, is a Claim, not a Concept. Use bold inline tags: **Claim:**, **Grounds:**, **Warrant:**, **Qualifier:**, **Rebuttal:**. Most machine-rhetorics statements about how AI systems behave are claims and need this.

**Don't invent names, dates, sources or numbers.**
(Added 2026-12-16.) Greek and Latin names come from Silva or a cited primary source. When a name or fact comes from somewhere else, say where. Open questions go in a `> [!note] For Lance` callout.

**Credit Silva on the home page; don't label our own material.**
(Changed 2026-12-21, Lance: "I want this to be a new thing … not just a regurgitation of Silva. We are just using it as a base." Later the same day: cite Silva in entries only "if its clearly his thought (not just general knowledge about the rhetorical term). Attributing him on the home page should be good enough.") This is a new work built on Silva Rhetoricae. The home page, README and license carry the attribution, and each entry keeps `silva_url`, the attribution field and its Sources list. In the body, add an inline citation only where a passage is clearly Silva's own idea, not general knowledge about the term. Our own material carries no label, so never write "Our reading" (all were removed 2026-12-21).

**Put each term's examples on its own page.**
(Added 2026-12-21, Lance.) A reader who opens only one entry should see its full example without clicking back. Each term carries its own developed workplace example, a worked AI example and a prompt block that applies the term, in the information-typed structure (`## Principle:` and `## Reference:` sections inside a fenced block). A set page keeps only what spans its members, such as a cross-member case, a comparison table and pointers. See `entries/branches-of-oratory/` for the sample.

**Follow the content models. Propose a new model or field to Lance rather than inventing one.**
(Added 2026-12-16.)

**Never hand-edit the contents block in `index.md`. Run `_tools/build_index.py`.** (Changed 2026-12-16: the generated list now lives on the home page.)

### No type labels in headings

(Added 2026-12-16, Lance.) Don't start a heading with an information-type label such as "Concept:". Write the heading so its wording tells the reader what kind of part it is, and put the type in the hidden marker under it, as `_models/term-entry.md` shows. The linter errors on a missing marker and warns on a visible label.
(Added 2026-12-16.)

**Merge synonyms into one entry, named with the Greek term by default.**
(Added 2026-12-16, Lance.) When Silva Rhetoricae gives one figure two names, usually Greek and Latin, write one entry under the Greek name and list the others in `names`. If the Latin or English name is clearly the one readers know, don't switch it on your own: list it for Lance to decide. Keep figures apart when Silva defines them differently, even if it calls them equivalent. Exceptions Lance approved on 2026-12-16, which keep their names: alliteration, assonance, consonance, conduplicatio, traductio, repotia, commoratio and pleonasm.

**Give every merged alternate name a stub page.**
(Added 2026-12-16, Lance.) A stub (`kind: stub`, from `_templates/stub.md`) says in two or three sentences what the name is and links to the main entry with `see`. Stubs are not set members and are not counted as entries; the linter checks them separately.

**Link with relative Markdown links in the body; keep `[[id]]` in frontmatter.**
(Added 2026-12-18, Lance.) In an entry's body, link to another entry with a relative Markdown link whose text is the target's title, such as `[epistrophe](epistrophe.md)` in the same folder or `[stasis](../canons-of-rhetoric/stasis.md)` in another. These resolve on GitHub and on GitHub Pages. Frontmatter fields (`in_set`, `part_of`, `members`, `see`, `related` and the other relations) keep the `"[[id]]"` form, because the linter, the index and the graph export read them as ids. If you draft a body with `[[id]]` links, run `python3 _tools/wikilinks_to_md.py path/to/entry.md` before linting; the linter rejects wiki links left in a body and any link path that does not resolve.

**Keep the licenses and credits intact.**
(Added 2026-12-18, Lance.) Content is CC BY 4.0 (`LICENSE`); scripts in `_tools/` are MIT (`_tools/LICENSE`). Material adapted from Silva Rhetoricae keeps its CC BY 3.0 credit: never drop an entry's `attribution` field or its Silva line in Sources. Don't change either license without Lance.

**Track Lance's review in frontmatter.**
(Added 2026-12-18, Lance.) Every term and set entry carries `review_status` (`unreviewed` or `reviewed`) and `reviewed_on` (empty, or the review date as YYYY-MM-DD). New entries start as `unreviewed` with `reviewed_on` empty. Set an entry to `reviewed`, with the date, only when Lance has reviewed it himself in the rhetoric channel, and make his requested edits in the same commit. A model's own check never counts as review. The `status` field (draft, ready and so on) is separate and tracks the writing, not his review. The linter checks both fields.

**Log each review day in `review-log/`.**
(Added 2026-12-22, Lance.) `review-log/` holds one file per review day, named `YYYY-MM-DD.md`. Whoever applies a review's changes updates that day's file, including its status line.

**Follow `STYLE.md` on every entry you write or edit.**
(Added 2026-12-28, Lance: extract the principles behind his review edits and apply them to all entries.) `STYLE.md` collects the rules his edits imply. When a review edit implies a new rule, add it to `STYLE.md` with its date in the same commit.

**Write in Lance's style.**
(Added 2026-12-16.) Sentence-case headings. Bullets only for short items; use tables for longer comparable items. Vary sentence structure. Avoid AI-tell words (delve, crucial, robust, seamless, tapestry, landscape) and stock phrases ("it's important to note"). AI does not "think"; content "shapes" models rather than "training" them. Let facts carry the weight.

<!-- PROCESS -->
## How it fits the system

Lance keeps three Obsidian vaults that model the conventions used here: kb2 (his main knowledge base and its information-type rules), the Research KB (a formal, chunked collection, the closest model) and Teaching Hub (published course material). This repository is separate from all three and lives on GitHub. It can be opened as an Obsidian vault: entry bodies use relative Markdown links, which Obsidian follows, and frontmatter uses `[[id]]`.

The planned path for the data is schema.org now, SKOS and RDF later. Field names stay readable in frontmatter; `_models/term-entry.md` holds the mapping table from each field to schema.org, so an exporter can read the files without changing them.

Agents work on a branch or directly on `main` as Lance directs, in small commits with plain messages. Each operation gets one line in `log.md`.

<!-- TASK -->
## Every session

At the start:
1. Read this file, `STYLE.md`, `HANDOFF.md`, the newest lines of `log.md` and `TASKS.md`.
2. Check which stage Lance last approved. Work only inside it.
3. Match the request against the skills table above and load any skill that fits.

When writing or changing entries:
4. Copy `_templates/term-entry.md`, fill every required field, and type each part with the Decision Guide. Write and edit to `STYLE.md`.
5. Convert any `[[id]]` body links with `python3 _tools/wikilinks_to_md.py`, then run `python3 _tools/lint.py`. Fix errors; report warnings you leave.
6. Run `python3 _tools/build_index.py`.
7. Run `ai-slop-check` on new prose if you have it.

At the end:
8. Commit in small steps and push.
9. Add one line per operation to `log.md`, update `HANDOFF.md`, and report to Lance. Then stop.
