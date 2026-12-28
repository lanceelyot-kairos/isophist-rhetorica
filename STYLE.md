# Style guide

How entries in Isophist Rhetorica are written. Every agent that drafts or edits an entry follows this page, and so does the weekday review. The rules come from Lance's own edits and what he has said in review (December 21 to 28, 2026). When a new review edit implies a rule, add it here with its date.

`AGENTS.md` holds the standing rules for working in the repository. This page covers only how the prose reads.

## Sentences

**No semicolons joining clauses.** Split them into two sentences. (Lance's edits, 2026-12-23, 2026-12-28.) Semicolons stay only where they separate citations in a Sources list or front matter.

**Plain words, varied sentences.** Avoid AI-tell words and stock phrases, as `AGENTS.md` lists them. Let facts carry the weight.

## The opening part

**The name and where it comes from stand alone.** The first paragraph of "What … is" gives the term's name, its etymology and its Greek, Latin or English names, and nothing else. What the thing is or does starts a new paragraph. (Lance's edit to epideictic, 2026-12-23.)

> Epideictic oratory comes from a Greek word meaning "fit for display" and is also called ceremonial or demonstrative. Cicero and the *Rhetorica ad Herennium* call it *genus demonstrativum*.
>
> It addresses public occasions in the here and now …

## Paragraphs

**Keep paragraphs short.** Three or four sentences is plenty.

**Break where the text turns from principle to application.** When a paragraph moves from how a term works in general to what it looks like in workplace writing, start a new paragraph there. (Lance's edit, 2026-12-23.)

**Use a table for comparable items.** When several items each need more than a few words, such as Aristotle's five subjects of deliberation beside their workplace equivalents, put them in a table rather than a run of sentences. (Lance's edit to deliberative, 2026-12-22.)

## When it works and when it misfires

**Develop the principle section.** Two sentences is too thin. (Lance flagged judicial and arrangement, 2026-12-28.) Give at least two short paragraphs: first why the term works and how it misfires, then what that looks like in professional writing. Cite a primary source by book and section where the point comes from one, such as Aristotle, *Rhetoric* 1.9.35-36.

## Names

**Give the recorded name.** Where Silva Rhetoricae or a standard primary source gives a Greek or Latin name, put it in the names table instead of "None recorded". (Lance's edit to epideictic, 2026-12-23.) Never invent a name. If the name comes from somewhere other than Silva, add the source to Sources.

**Keep the three places in step.** A name added to the opening also goes in the names table and in `names` in the front matter.

## Links

**Link every term that has an entry.** Wherever a page names a term the collection covers, such as the special topics on a branch page, link it in the body and add it to `related`. (Lance's edits, 2026-12-23, 2026-12-28.) Link the first mention in each part, not every mention.

**Point a term with no entry to the entry that covers it.** Say so in brackets, as in "the *suasoria* (see [declamation](../rhetorical-pedagogy/declamation.md))". (Lance's edit to deliberative, 2026-12-22.)

## Silva and our own material

**Don't label our material.** Never write "Our reading" or any other label for the collection's own interpretation. (Lance, 2026-12-21.)

**Cite Silva in the body only for Silva's own idea.** The home page attribution covers general knowledge about a term. (Lance, 2026-12-21: "Attributing him on the home page should be good enough.") Write "It is a kind of metaplasm", not "Silva calls it a metaplasm". Keep an inline mention where the point is Silva's own choice, such as how Silva groups a figure, an example Silva chose or a reading no other source gives. Each entry keeps its `silva_url`, `attribution` and Silva line in Sources.

## Examples and the AI section

**Each term carries its own examples.** A reader who opens one page should see a full example without clicking back to the set page. (Lance, 2026-12-21.)

**Develop the workplace example as one running case.** Name the situation, the document and what changed because of the term.

**Check the facts inside an example.** A date has to match its weekday, and a case shared across pages keeps the same numbers. (Lance caught "the November 3 weekend", 2026-12-22.)

**The AI section has a worked example and a prompt block.** Show a model's output going wrong, then a block in Lance's structured approach (`## Principle:` and `## Reference:` sections inside a fenced block) that fixes it. (Lance, 2026-12-21.) Tag disputed statements about how models behave with **Claim:**, **Grounds:** and **Qualifier:**.

## Sources and recent scholarship

**Add recent scholarship where it sharpens a section.** A review lead can go into the principle or concept section when Lance approves it. (Lance, 2026-12-28.) Say only what the source says. Check the source page before writing.

**Cite it the same way each time.**

- In the body: the author's name, the italic title and the year, as in "Laurent Pernot builds on this in *Epideictic Rhetoric* (2015)."
- In Sources: Author, *Title* (Publisher, Year), then the page address in angle brackets if there is one. A journal article or review gives the journal, volume and year in place of the publisher.
