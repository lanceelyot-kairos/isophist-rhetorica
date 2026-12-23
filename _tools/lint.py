#!/usr/bin/env python3
"""Check entries against _tools/schema.yaml and ontology/. Run from the repository root.

Errors make the exit code 1. Warnings are printed but do not fail.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = yaml.safe_load((ROOT / "_tools/schema.yaml").read_text())
SETS = yaml.safe_load((ROOT / "ontology/sets.yaml").read_text())
RELS = yaml.safe_load((ROOT / "ontology/relations.yaml").read_text())
LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
MDLINK = re.compile(r"\]\(([^)\s]+?\.md)(?:#[^)]*)?\)")
MARKER = re.compile(r"^<!-- type: ([a-z-]+)(?:; part: ([a-z-]+))? -->$")


def load(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, text
    fm, _, body = text[4:].partition("\n---\n")
    return yaml.safe_load(fm) or {}, body


def links(value):
    vals = value if isinstance(value, list) else [value]
    out = []
    for v in vals:
        if isinstance(v, str):
            out += [m.strip().rstrip("\\") for m in LINK.findall(v)]
    return out


def main():
    errors, warnings = [], []
    entries = {}
    for path in sorted((ROOT / "entries").rglob("*.md")):
        fm, body = load(path)
        if fm is None:
            errors.append(f"{path.relative_to(ROOT)}: no frontmatter")
            continue
        entries[path.stem] = (path, fm, body)

    planned = set(SETS.get("planned_terms", []))
    for stem, (path, fm, body) in entries.items():
        rel = path.relative_to(ROOT)
        kind = fm.get("kind")
        if kind not in SCHEMA["kinds"]:
            errors.append(f"{rel}: kind '{kind}' not allowed")
            continue
        spec = SCHEMA["kinds"][kind]
        for field in spec["required"]:
            if fm.get(field) in (None, "", []) and field not in ("ordered",):
                errors.append(f"{rel}: missing required field '{field}'")
        for field, allowed in SCHEMA["allowed"].items():
            if field in fm and fm[field] not in allowed:
                errors.append(f"{rel}: {field} '{fm[field]}' not in {allowed}")
        if kind in ("term", "set"):
            if "reviewed_on" not in fm:
                errors.append(f"{rel}: missing field 'reviewed_on' (leave empty until reviewed)")
            ro = fm.get("reviewed_on")
            ok_date = ro is not None and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(ro))
            if fm.get("review_status") == "reviewed" and not ok_date:
                errors.append(f"{rel}: review_status reviewed needs reviewed_on as YYYY-MM-DD")
            if fm.get("review_status") == "unreviewed" and ro not in (None, ""):
                errors.append(f"{rel}: reviewed_on is set but review_status is unreviewed")
        if fm.get("id") != stem:
            errors.append(f"{rel}: id '{fm.get('id')}' does not match file name")
        if fm.get("silva_url") and fm.get("attribution") != SCHEMA["attribution"]:
            errors.append(f"{rel}: silva_url set but attribution line missing or changed")
        found = set()
        lines = body.split("\n")
        in_fence = False
        for i, line in enumerate(lines):
            if line.startswith("```"):
                in_fence = not in_fence  # skip headings inside code blocks, such as prompt blocks
                continue
            if in_fence or not line.startswith("## "):
                continue
            heading = line[3:]
            if any(heading.startswith(label + ":") for label in SCHEMA["old_labels"]):
                warnings.append(f"{rel}: heading '## {heading}' shows a type label; let the wording signal the type")
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            m = MARKER.match(nxt)
            if not m:
                errors.append(f"{rel}: heading '## {heading}' has no type marker on the next line")
                continue
            ptype, part = m.group(1), m.group(2)
            if ptype not in SCHEMA["part_types"]:
                errors.append(f"{rel}: heading '## {heading}' has unknown type '{ptype}'")
            found.add(ptype)
            if part:
                found.add(f"{ptype}/{part}")
        for req in spec["required_parts"]:
            if req not in found:
                errors.append(f"{rel}: missing required part '{req}'")
        in_set = links(fm.get("in_set", ""))
        if kind == "term" and in_set and in_set[0] in SCHEMA.get("exercise_sets", []):
            for req in SCHEMA["exercise_parts"]:
                if req not in found:
                    errors.append(f"{rel}: exercise entry missing required part '{req}'")
        # Links in frontmatter and body
        all_links = []
        for field in SCHEMA["link_fields"] + ["see"]:
            all_links += links(fm.get(field, []))
        # Body links are relative Markdown links ([text](../set/id.md)); [[id]] stays in frontmatter only.
        if LINK.search(body):
            errors.append(f"{rel}: wiki link in body; run _tools/wikilinks_to_md.py")
        for href in MDLINK.findall(body):
            if "://" in href:
                continue
            if not (path.parent / href).resolve().is_file():
                errors.append(f"{rel}: link path '{href}' does not resolve to a file")
            all_links.append(Path(href).stem)
        for target in sorted(set(all_links)):
            if target in entries:
                continue
            if target in planned:
                warnings.append(f"{rel}: links to planned entry '{target}' (not written yet)")
            else:
                errors.append(f"{rel}: broken link '[[{target}]]' (not an entry or a planned term)")

    # Inverse consistency for precedes/follows
    for stem, (path, fm, _) in entries.items():
        for target in links(fm.get("precedes", [])):
            if target in entries and stem not in links(entries[target][1].get("follows", [])):
                errors.append(f"{stem} precedes {target}, but {target} does not list it under follows")
        for target in links(fm.get("opposes", [])):
            if target in entries and stem not in links(entries[target][1].get("opposes", [])):
                warnings.append(f"opposes is symmetric: {target} should list {stem}")
        for target in links(fm.get("contrasts_with", [])):
            if target in entries and stem not in links(entries[target][1].get("contrasts_with", [])):
                warnings.append(f"contrasts_with is symmetric: {target} should list {stem}")

    # Stubs point to a written term that lists the stub's name
    for stem, (path, fm, _) in entries.items():
        if fm.get("kind") != "stub":
            continue
        targets = links(fm.get("see", ""))
        if len(targets) != 1 or targets[0] not in entries or entries[targets[0]][1].get("kind") != "term":
            errors.append(f"{stem}: stub 'see' must link to one written term entry")
            continue
        tnames = entries[targets[0]][1].get("names") or {}
        flat = [n.lower() for v in tnames.values() for n in (v or [])]
        if stem.replace("-", " ") not in flat:
            warnings.append(f"{stem}: stub name not listed in the names of {targets[0]}")

    # Set membership
    for stem, (path, fm, _) in entries.items():
        if fm.get("kind") == "set":
            for m in links(fm.get("members", [])):
                if m in entries and stem not in links(entries[m][1].get("in_set", "")):
                    errors.append(f"{m} is a member of {stem} but in_set does not say so")

    for w in sorted(set(warnings)):
        print("warning:", w)
    for e in errors:
        print("error:", e)
    n_stubs = sum(1 for _, fm, _ in entries.values() if fm.get("kind") == "stub")
    print(f"{len(entries) - n_stubs} entries, {n_stubs} stubs, {len(errors)} errors, {len(set(warnings))} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
