#!/usr/bin/env python3
"""Create a dated Markdown reading note and add it to the local index."""

import argparse
from datetime import date
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="Topic covered in the reading session")
    parser.add_argument("--date", type=date.fromisoformat, default=date.today(),
                        help="Session date (YYYY-MM-DD); defaults to local today")
    args = parser.parse_args()
    title = " ".join(args.title.split())
    if not title:
        parser.error("title must not be empty")
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if not slug:
        parser.error("title must include at least one ASCII letter or digit")

    root = Path(__file__).resolve().parents[1]
    note_path = root / "notes" / f"{args.date.isoformat()}-{slug}.md"
    index_path = root / "notes" / "README.md"
    index = index_path.read_text(encoding="utf-8")
    marker = "<!-- notes:end -->"
    if index.count(marker) != 1:
        parser.error("notes/README.md must contain exactly one notes:end marker")
    content = (root / "templates" / "note.md").read_text(encoding="utf-8")
    content = content.replace("{{title}}", title).replace("{{date}}", str(args.date))
    try:
        with note_path.open("x", encoding="utf-8") as note:
            note.write(content)
    except FileExistsError:
        parser.error(f"note already exists: {note_path.relative_to(root)}")

    # Escape characters that would otherwise alter the Markdown link label.
    label = re.sub(r"([\\\[\]`*_<>])", r"\\\1", title)
    entry = f"- {args.date} — [{label}]({note_path.name})\n"
    try:
        index_path.write_text(index.replace(marker, entry + marker), encoding="utf-8")
    except OSError:
        note_path.unlink()
        raise
    print(f"Created {note_path.relative_to(root)}")
    print("Updated notes/README.md. Edit your note, review the diff, then commit.")


if __name__ == "__main__":
    main()
