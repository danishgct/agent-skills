#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Scaffold a project from the tree in FOLDER_STRUCTURE.md.

Core (●) entries are always created; optional (○) entries and apps only on
request. File contents come from templates/, which mirrors the tree; an entry
without a template gets a short stub.

It is safe to re-run. Existing files are never overwritten, with one exception:
docs/README.md gets a status row for each document added later. Its other text
is left alone.

  uv run --script scripts/scaffold.py --list
  uv run --script scripts/scaffold.py ../my-project --app web --app api \\
      --with openapi.yaml --with DATA_MODEL.md --feature 001-sign-in
"""

import argparse
import itertools
import json
import re
import sys
from pathlib import Path
from typing import NamedTuple

HOME = Path(__file__).resolve().parent.parent
STRUCTURE = HOME / "FOLDER_STRUCTURE.md"
TEMPLATES = HOME / "templates"
INDEX = "docs/README.md"
FEATURE = "001-feature-name"
ENTRY = re.compile(r"^((?:│   |    )*)[├└]── (\S+)\s*([●○]?)\s*(.*)$")
ACRONYMS = {"PRD", "MVP", "AGENTS"}
# Claude Code imports the shared instructions, so they live in one file.
CLAUDE_MD = "@AGENTS.md\n"
PLATFORM_TITLES = {"Web": "web", "iOS": "ios", "Android": "android"}


class Entry(NamedTuple):
    path: str  # relative to the project root, no trailing slash
    is_dir: bool
    kind: str  # "core", "optional" or "app"
    note: str


def parse(text):
    block = re.search(r"^```\n(.*?)^```", text, re.M | re.S)
    if not block:
        raise ValueError("no fenced tree found")
    entries = []
    stack = []  # (name, kind) of the current ancestors
    for line in block.group(1).splitlines()[1:]:  # first line is the root
        if not line.strip(" │"):
            continue
        match = ENTRY.match(line)
        if not match:
            raise ValueError(f"cannot parse tree line: {line!r}")
        indent, raw, marker, note = match.groups()
        depth = len(indent) // 4
        if depth > len(stack):
            raise ValueError(f"bad indentation: {line!r}")
        del stack[depth:]
        name = raw.rstrip("/")
        if [n for n, _ in stack] == ["apps"]:
            kind = "app"
        elif marker:
            kind = "optional" if marker == "○" else "core"
        else:  # unmarked entries follow their parent
            kind = stack[-1][1] if stack else "core"
        stack.append((name, kind))
        path = "/".join(n for n, _ in stack)
        entries.append(Entry(path, raw.endswith("/"), kind, note.strip()))
    if not entries:
        raise ValueError("the tree is empty")
    return entries


def select(entries, extras, apps, everything):
    """Return the entries to create, rejecting names that match nothing."""
    optional = [e for e in entries if e.kind == "optional"]
    chosen = set()
    for extra in extras:
        wanted = extra.strip("/")
        hits = [e.path for e in optional if wanted in (e.path, e.path.split("/")[-1])]
        if not hits:
            raise ValueError(f"unknown optional entry: {extra} (see --list)")
        chosen.update(hits)
    known = {e.path.split("/")[1] for e in entries if e.kind == "app"}
    if "all" in apps:
        apps = known
    for app in apps:
        if app not in known:
            raise ValueError(f"unknown app: {app} (choose from all, {', '.join(sorted(known))})")
    return [
        e
        for e in entries
        if e.kind == "core"
        or everything
        or e.path in chosen
        or (e.kind == "app" and e.path.split("/")[1] in apps)
    ]


def fill(text, project, feature="", app="", status_table=""):
    values = {"project": project, "feature": feature, "app": app, "status_table": status_table}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values.get(m[1], m[0]), text)


def stub(entry, project):
    """Fallback text for a file that has no template."""
    path = Path(entry.path)
    if path.suffix != ".md":
        return ""
    if entry.path == "README.md":
        title = project
    else:
        words = path.stem.replace("_", " ").split()
        title = " ".join(w if w in ACRONYMS else w.lower() for w in words)
        title = title[0].upper() + title[1:]
    # The note on an optional entry is the condition for creating it, not a summary.
    summary = f"\n> {entry.note}\n" if entry.note and entry.kind == "core" else ""
    return f"# {title}\n{summary}"


def content(entry, project, feature):
    if entry.path == "CLAUDE.md":
        return CLAUDE_MD
    template = TEMPLATES / entry.path
    if not template.is_file():
        return stub(entry, project)
    if template.suffix in {".yaml", ".yml"}:
        project = json.dumps(project)[1:-1]  # escape for a double-quoted string
    return fill(template.read_text(encoding="utf-8"), project, feature)


def status_row(entry, present):
    name = entry.path[len("docs/"):]
    if present:
        return f"| [{name}]({name}) | Not started | | |"
    return f"| {name} | Optional: {entry.note} | | |"


def row_name(line):
    """Return (document, has a file) for a status row, else None. Cells may be padded by a formatter."""
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    if not line.lstrip().startswith("|") or len(cells) < 2:
        return None
    link = re.match(r"\[([^\]]+)\]\(", cells[0])
    if link:
        return link[1], True
    return (cells[0], False) if cells[1].startswith("Optional:") else None


def keep_apps(text, apps):
    """Drop task sections for platforms the project does not have, then renumber."""
    if apps:
        for title, app in PLATFORM_TITLES.items():
            if app not in apps:
                text = re.sub(rf"^## {title}\n.*?(?=^## )", "", text, flags=re.M | re.S)
    numbers = itertools.count(1)
    return re.sub(r"^- \[ \] T\d+:", lambda _: f"- [ ] T{next(numbers)}:", text, flags=re.M)


def is_document(entry):
    return entry.path.startswith("docs/") and not entry.is_dir and entry.path != INDEX


def update_index(path, entries, added, dry_run):
    """Give newly added documents a status row in an index that already exists."""
    lines = path.read_text(encoding="utf-8").splitlines()
    changed = 0
    for entry in added:
        row = status_row(entry, True)
        name = entry.path[len("docs/"):]
        named = [row_name(line) for line in lines]
        if (name, True) in named:
            continue
        optional = [i for i, found in enumerate(named) if found == (name, False)]
        if optional:
            lines[optional[0]] = row
        else:
            order = [e.path[len("docs/"):] for e in entries if is_document(e)]
            rows = [i for i, found in enumerate(named) if found and found[0] in order]
            if not rows:
                return  # the table was removed or rewritten, so leave the file alone
            # After the nearest document that comes before it in the tree.
            before = order[: order.index(name)]
            earlier = [i for i in rows if named[i][0] in before]
            lines.insert(earlier[-1] + 1 if earlier else rows[0], row)
        changed += 1
    if changed:
        print(f"  update  {INDEX} ({changed} status row(s))")
        if not dry_run:
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def report_old_index(path):
    """Name what an index from an older template lacks. The script never edits its other text."""
    template = TEMPLATES / INDEX
    if not template.is_file():
        return
    text = path.read_text(encoding="utf-8")
    wanted = re.findall(r"^## .+$", template.read_text(encoding="utf-8"), flags=re.M)
    missing = [title for title in wanted if title not in text.splitlines()]
    if missing:
        names = ", ".join(title[3:] for title in missing)
        print(f"  note    {INDEX} has no section: {names}. Copy it from {template}")


def scaffold(root, entries, chosen, features, dry_run):
    created = skipped = 0

    def write(path, text):
        """Create a file unless it exists. Return True if it was new."""
        nonlocal created, skipped
        rel = path.relative_to(root)
        if path.exists() or path.is_symlink():
            skipped += 1
            if path.parent == root:
                print(f"  keep    {rel} (exists)")
            return False
        parent = next(p for p in path.parents if p.exists())
        if not parent.is_dir():
            raise ValueError(f"{parent} is a file, not a folder")
        created += 1
        print(f"  create  {rel}")
        if not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as handle:
                handle.write(text)
        return True

    index = root / INDEX
    had_index = index.is_file()
    parents = {e.path.rpartition("/")[0] for e in chosen}
    apps = {e.path.split("/")[1] for e in chosen if e.kind == "app"}
    apps |= {e.path.split("/")[1] for e in entries if e.kind == "app" and (root / e.path).is_dir()}
    added = []
    work = [(e, f) for e in chosen for f in (features if FEATURE in e.path else features[:1])]
    for entry, feature in work:
        path = root / entry.path.replace(FEATURE, feature)
        if entry.path == INDEX:
            rows = ["| Document | Status | Owner | Approver |", "| --- | --- | --- | --- |"]
            rows += [
                status_row(e, e in chosen or (root / e.path).exists())
                for e in entries
                if is_document(e)
            ]
            template = TEMPLATES / INDEX
            if template.is_file():
                text = template.read_text(encoding="utf-8")
            else:
                text = "# Documentation index\n\n{{status_table}}\n"
            write(path, fill(text, root.name, status_table="\n".join(rows)))
        elif not entry.is_dir:
            text = content(entry, root.name, feature)
            if path.name == "tasks.md":
                text = keep_apps(text, apps)
            if write(path, text) and is_document(entry):
                added.append(entry)
        elif entry.kind == "app":
            template = TEMPLATES / entry.path / "AGENTS.md"
            text = template.read_text(encoding="utf-8") if template.is_file() else "# {{app}} app\n"
            write(path / "AGENTS.md", fill(text, root.name, app=path.name))
            write(path / "CLAUDE.md", CLAUDE_MD)
        elif entry.path not in parents:
            # Only fill new or empty folders, so deleted starter files stay deleted.
            if path.is_dir() and any(path.iterdir()):
                continue
            folder = TEMPLATES / entry.path
            starters = sorted(f for f in folder.glob("*") if f.is_file() and f.name != ".DS_Store")
            for starter in starters:
                write(path / starter.name, fill(starter.read_text(encoding="utf-8"), root.name))
            if not starters:
                # Git does not track empty folders, so leave a placeholder.
                write(path / ".gitkeep", "")
    if had_index and added:
        update_index(index, entries, added, dry_run)
    if had_index:
        report_old_index(index)
    verb = "Would create" if dry_run else "Created"
    print(f"{verb} {created} file(s), skipped {skipped} existing, in {root}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("target", nargs="?", type=Path, help="project folder to create or fill in")
    parser.add_argument("--app", action="append", default=[], metavar="NAME",
                        help="app to create under apps/, or 'all' (repeatable)")
    parser.add_argument("--with", dest="extras", action="append", default=[], metavar="ENTRY",
                        help="optional entry to include, by name or path (repeatable)")
    parser.add_argument("--all", action="store_true", help="include every optional entry and app")
    parser.add_argument("--feature", dest="features", action="append", default=[], metavar="NAME",
                        help=f"specs/ folder to create, repeatable (default: {FEATURE}, if specs/ has none yet)")
    parser.add_argument("--dry-run", action="store_true", help="show what would be created")
    parser.add_argument("--list", action="store_true", help="list optional entries and apps, then exit")
    args = parser.parse_args()

    if not args.list and args.target is None:
        parser.error("target is required (or use --list)")
    for feature in args.features:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", feature):
            parser.error("--feature must be a plain folder name, such as 001-login")
    try:
        entries = parse(STRUCTURE.read_text(encoding="utf-8"))
        if args.list:
            for e in entries:
                if e.kind != "core":
                    print(f"{e.kind:<9} {e.path:<40} {e.note}".rstrip())
            return
        chosen = select(entries, args.extras, args.app, args.all)
        root = args.target.expanduser().resolve()
        if root.exists() and not root.is_dir():
            raise ValueError(f"{root} is a file, not a folder")
        specs = root / "specs"
        if not args.features and specs.is_dir() and any(p.is_dir() for p in specs.iterdir()):
            # Real features exist already, so do not add the placeholder one.
            chosen = [e for e in chosen if FEATURE not in e.path]
        scaffold(root, entries, chosen, args.features or [FEATURE], args.dry_run)
    except (OSError, ValueError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
