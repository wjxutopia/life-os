#!/usr/bin/env python3
"""Batch add aliases to learning vault concept/lesson files.
For files named NN_短名.md → aliases: [短名]
For files named 概念N-短名.md → aliases: [短名]
"""
import re
from pathlib import Path

LEARNING = Path(r"E:/life-os/learning")

def extract_short_name(stem: str) -> str | None:
    """Extract the short name from a numbered filename."""
    # Pattern: NN_名称 → 名称
    m = re.match(r"^\d{2}_(.+)$", stem)
    if m:
        return m.group(1)
    # Pattern: 概念N-名称 → 名称
    m = re.match(r"^概念\d+-(.+)$", stem)
    if m:
        return m.group(1)
    return None

def add_alias_to_frontmatter(text: str, alias: str) -> str:
    """Add aliases field to YAML frontmatter, or create frontmatter if none exists."""
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) < 3:
            return text
        fm = parts[1]
        body = parts[2]
        if re.search(r"^aliases:", fm, re.MULTILINE):
            return text
        fm = fm.rstrip("\n") + f"\naliases:\n  - \"{alias}\"\n"
        return f"---{fm}---{body}"
    else:
        # No frontmatter — create one with just aliases
        return f"---\naliases:\n  - \"{alias}\"\n---\n{text}"

def main():
    count = 0
    for f in sorted(LEARNING.rglob("*.md")):
        short = extract_short_name(f.stem)
        if not short:
            continue

        # Skip research files (keep them for later manual mapping)
        if "research" in str(f):
            continue

        text = f.read_text(encoding="utf-8")
        new_text = add_alias_to_frontmatter(text, short)
        if new_text != text:
            f.write_text(new_text, encoding="utf-8")
            count += 1
            if count <= 10:
                print(f"  + {f.relative_to(LEARNING)} → alias: {short}")

    print(f"\nDone. {count} files updated.")

if __name__ == "__main__":
    main()
