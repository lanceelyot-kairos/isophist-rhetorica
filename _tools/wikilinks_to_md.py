"""Convert [[wiki links]] in entry bodies to relative Markdown links.

Frontmatter keeps the [[id]] form: it is data for the linter, the index and
the knowledge-graph export, and GitHub Pages does not render it. Only the body,
which Pages and GitHub do render, is converted.

  [[anaphora]]               -> [anaphora](../figures-of-repetition/anaphora.md)
  [[progymnasma-fable|Fable]] -> [Fable](progymnasma-fable.md)
  [[stasis#history]]         -> [stasis](../canons-of-rhetoric/stasis.md#history)

Link text is the target's title, with its first letter lowercased unless the
link starts a line, a sentence, a list item or a table cell. A link to an id
with no entry file is left alone and reported.

Usage: python3 _tools/wikilinks_to_md.py [files...]   (default: every entry)
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "entries"
WIKI = re.compile(r"\[\[([^\]|#\\]+)(#[^\]|\\]*)?(?:\\?\|([^\]]*))?\]\]")
START = re.compile(r"^\s*(?:[-*>]|\d+\.)?\s*$|\|\s*$|[.!?]\s+$|:\*\*\s+$")


def index():
    paths, titles = {}, {}
    for p in ENTRIES.rglob("*.md"):
        paths[p.stem] = p
        m = re.search(r"^title:\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
        titles[p.stem] = m.group(1).strip().strip('"') if m else p.stem
    return paths, titles


def convert(path, paths, titles, missing):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return 0
    end = text.index("\n---", 3) + 4
    fm, body = text[:end], text[end:]
    count = 0

    def repl(m):
        nonlocal count
        target, anchor, label = m.group(1).strip(), m.group(2) or "", m.group(3)
        if target not in paths:
            missing.append(f"{path.relative_to(ROOT)}: {target}")
            return m.group(0)
        rel = os.path.relpath(paths[target], path.parent).replace(os.sep, "/")
        if label:
            text_ = label
        else:
            title = titles[target]
            before = body[body.rfind("\n", 0, m.start()) + 1:m.start()]
            at_start = bool(START.search(before))
            text_ = title if at_start else title[:1].lower() + title[1:]
        count += 1
        return f"[{text_}]({rel}{anchor})"

    new_body = WIKI.sub(repl, body)
    if count:
        path.write_text(fm + new_body, encoding="utf-8")
    return count


def main():
    paths, titles = index()
    files = [Path(f).resolve() for f in sys.argv[1:]] or sorted(ENTRIES.rglob("*.md"))
    missing, total, changed = [], 0, 0
    for f in files:
        n = convert(f, paths, titles, missing)
        total += n
        changed += bool(n)
    for m in missing:
        print("unresolved:", m)
    print(f"{total} links converted in {changed} files, {len(missing)} unresolved")


if __name__ == "__main__":
    main()
