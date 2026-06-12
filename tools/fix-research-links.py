#!/usr/bin/env python3
"""Fix research file wikilinks to point to correct concepts/ files."""
import re
from pathlib import Path

VAULT = Path(r"E:/life-os")
RESEARCH = VAULT / "learning/AI工程师/research"
CONCEPTS = VAULT / "learning/AI工程师/concepts"

# Build: concept_number -> relpath
concept_index = {}
for f in sorted(CONCEPTS.glob("*.md")):
    m = re.match(r"^(\d{2})_(.+)$", f.stem)
    if m:
        num = int(m.group(1))
        rel = str(f.relative_to(VAULT)).replace("\\", "/")
        concept_index[num] = rel

def extract_concept_num(target: str) -> int | None:
    """Extract concept number from link target."""
    m = re.match(r"^概念(\d+)", target)
    if m:
        return int(m.group(1))
    m = re.match(r"^concept-(\d+)", target)
    if m:
        return int(m.group(1))
    return None

def strip_code_blocks(text):
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`[^`]+`', '', text)
    return text

def fix_file(filepath: Path) -> int:
    text = filepath.read_text(encoding="utf-8")
    clean = strip_code_blocks(text)

    pattern = r'(!?)\[\[([^\]|#]+)([#|][^\]]*)?\]\]'
    replacements = {}

    for m in re.finditer(pattern, clean):
        target = m.group(2).strip().rstrip("\\")
        num = extract_concept_num(target)
        if num is None or num not in concept_index:
            continue

        old = m.group(0)
        prefix = m.group(1) or ""
        suffix = m.group(3) or ""  # |alias or #heading

        new_path = concept_index[num]
        # Keep any existing alias, or use the original target as display text
        if suffix:
            new = f"{prefix}[[{new_path}{suffix}]]"
        else:
            new = f"{prefix}[[{new_path}|{target}]]"

        if old != new:
            replacements[old] = new

    if not replacements:
        return 0

    new_text = text
    for old, new in replacements.items():
        new_text = new_text.replace(old, new)

    if new_text != text:
        filepath.write_text(new_text, encoding="utf-8")
    return len(replacements)

def main():
    import sys
    dry_run = "--dry-run" in sys.argv

    total, files = 0, 0
    for f in sorted(RESEARCH.rglob("*.md")):
        n = fix_file(f)
        if n > 0:
            files += 1
            total += n
            rel = str(f.relative_to(VAULT)).replace("\\", "/")
            print(f"  {rel}: {n} links")

    tag = "[DRY RUN] " if dry_run else ""
    print(f"\n{tag}Fixed {total} links in {files} files.")

if __name__ == "__main__":
    main()
