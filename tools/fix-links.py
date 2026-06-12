#!/usr/bin/env python3
"""Fix short-name wikilinks in learning/ to use full filenames.
[[冲突设计]] -> [[02_冲突设计|冲突设计]]
"""
import re, sys
from pathlib import Path
from collections import defaultdict

VAULT = Path(r"E:/life-os")
LEARNING = VAULT / "learning"

def build_mapping():
    mapping = defaultdict(dict)
    for f in LEARNING.rglob("*.md"):
        if "research" in str(f) or "subagents" in str(f):
            continue
        m = re.match(r"^\d{2}_(.+)$", f.stem)
        if not m: m = re.match(r"^概念\d+-(.+)$", f.stem)
        if not m: continue
        short = m.group(1)
        parent = str(f.parent.relative_to(VAULT)).replace("\\", "/")
        mapping[short][parent] = str(f.relative_to(VAULT)).replace("\\", "/")
    return mapping

def pick_target(candidates: dict, source_parent: str) -> str:
    """Pick best target: same dir > concepts/ > lessons/ > first."""
    if source_parent in candidates:
        return candidates[source_parent]
    for key in ["/concepts/", "/lessons/"]:
        for d, p in candidates.items():
            if key in d:
                return p
    return list(candidates.values())[0]

def strip_code_blocks(text):
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`[^`]+`', '', text)
    return text

def fix_file(filepath: Path, mapping: dict) -> int:
    text = filepath.read_text(encoding="utf-8")
    source_parent = str(filepath.parent.relative_to(VAULT)).replace("\\", "/")
    cleanup = strip_code_blocks(text)

    pattern = r'(!?)\[\[([^\]|#]+)([#|][^\]]*)?\]\]'
    replacements = {}

    for m in re.finditer(pattern, cleanup):
        target = m.group(2).strip().rstrip("\\")
        if target not in mapping:
            continue
        old = m.group(0)
        prefix = m.group(1) or ""
        suffix = m.group(3) or ""
        new_target = pick_target(mapping[target], source_parent)
        if suffix:
            new = f"{prefix}[[{new_target}{suffix}]]"
        else:
            new = f"{prefix}[[{new_target}|{target}]]"
        if old != new:
            replacements[old] = new

    if not replacements:
        return 0

    new_text = text
    for old, new in replacements.items():
        new_text = new_text.replace(old, new, 1)

    if new_text != text:
        filepath.write_text(new_text, encoding="utf-8")
    return len(replacements)

def main():
    dry_run = "--dry-run" in sys.argv
    mapping = build_mapping()
    total, files = 0, 0

    for f in sorted(LEARNING.rglob("*.md")):
        if "research" in str(f) or "subagents" in str(f):
            continue
        n = fix_file(f, mapping)
        if n > 0:
            files += 1
            total += n
            rel = str(f.relative_to(VAULT)).replace("\\", "/")
            print(f"  {rel}: {n} links")

    tag = "[DRY RUN] " if dry_run else ""
    print(f"\n{tag}Fixed {total} links in {files} files.")

if __name__ == "__main__":
    main()
