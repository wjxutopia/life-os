#!/usr/bin/env python3
"""术语注册表漂移检测 — glossary ↔ wiki 双向对比。
用法：
  python tools/glossary-drift.py --json
"""
import sys, io, re, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import VAULT_ROOT, read_frontmatter, find_md_files


def parse_glossary() -> tuple[list[dict], set[str]]:
    """Parse glossary.md table. Returns (entries, referenced_source_names)."""
    text = (VAULT_ROOT / "zhishiku/wiki/glossary.md").read_text(encoding="utf-8")
    entries = []
    referenced_sources = set()

    in_table = False
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("| 术语 |"):
            in_table = True
            continue
        if not in_table or not line.startswith("|") or "---" in line:
            continue
        parts = [p.strip() for p in line.split("|")[1:-1]]
        if len(parts) < 4:
            continue
        term_cn = parts[0].strip()
        term_en = parts[1].strip()
        sources_raw = parts[2].strip()
        definition = parts[3].strip()

        # Extract wikilinks from sources
        source_links = []
        for m in re.finditer(r'\[\[([^\]|]+)', sources_raw):
            link = m.group(1)
            source_links.append(link)
            # Track referenced source names
            name = link.split("/")[-1] if "/" in link else link
            referenced_sources.add(name)

        entries.append({
            "term_cn": term_cn,
            "term_en": term_en,
            "source_links": source_links,
            "definition": definition,
        })

    return entries, referenced_sources


def get_source_pages() -> set[str]:
    """Get all existing source page names (without extension)."""
    sources = set()
    sources_dir = VAULT_ROOT / "zhishiku/wiki/sources"
    if sources_dir.exists():
        for f in sources_dir.glob("*.md"):
            sources.add(f.stem)
    return sources


def get_concept_titles() -> set[str]:
    """Get all concept frontmatter titles."""
    titles = set()
    concepts_dir = VAULT_ROOT / "zhishiku/wiki/concepts"
    if concepts_dir.exists():
        for f in concepts_dir.glob("*.md"):
            fm = read_frontmatter(f)
            if fm:
                titles.add(str(fm.get("title", "")))
    return titles


def get_glossary_terms() -> set[str]:
    """Get all Chinese terms from glossary."""
    entries, _ = parse_glossary()
    return {e["term_cn"] for e in entries}


def main():
    parser = argparse.ArgumentParser(description="术语注册表漂移检测")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    entries, referenced_sources = parse_glossary()
    source_pages = get_source_pages()
    concept_titles = get_concept_titles()
    glossary_terms = get_glossary_terms()

    # Check 1: glossary references to non-existent source pages
    broken_refs = []
    for ref in sorted(referenced_sources):
        if ref not in source_pages:
            broken_refs.append(ref)

    # Check 2: concepts not in glossary
    missing_from_glossary = sorted(concept_titles - glossary_terms)

    result = {
        "glossary_entries": len(entries),
        "referenced_sources": len(referenced_sources),
        "existing_source_pages": len(source_pages),
        "concept_titles": len(concept_titles),
        "broken_glossary_links": broken_refs,
        "missing_from_glossary": missing_from_glossary,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Glossary: {result['glossary_entries']} entries, references {result['referenced_sources']} sources")
        print(f"Existing sources: {result['existing_source_pages']}")
        print(f"Concept titles: {result['concept_titles']}")
        if broken_refs:
            print(f"\n❌ Broken glossary links ({len(broken_refs)}):")
            for r in broken_refs:
                print(f"  - {r}")
        else:
            print("\n✅ All glossary source references are valid")
        if missing_from_glossary:
            print(f"\n⚠️  Concepts missing from glossary ({len(missing_from_glossary)}):")
            for t in missing_from_glossary[:10]:
                print(f"  - {t}")
            if len(missing_from_glossary) > 10:
                print(f"  ... {len(missing_from_glossary) - 10} more")
        else:
            print("✅ All concepts registered in glossary")


if __name__ == "__main__":
    main()
