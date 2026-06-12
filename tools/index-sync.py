#!/usr/bin/env python3
"""Index 同步检查 — index.md ↔ wiki 实际文件双向对比。
用法：
  python tools/index-sync.py --json
"""
import sys, io, re, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import VAULT_ROOT


def parse_index_entries() -> dict[str, set[str]]:
    """Parse index.md → {section_type: {stem1, stem2, ...}}."""
    text = (VAULT_ROOT / "zhishiku/wiki/index.md").read_text(encoding="utf-8")
    sections = {}
    current_section = None

    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("## "):
            current_section = line[3:].strip()
            sections[current_section] = set()
        elif current_section and "[[" in line:
            m = re.search(r'\[\[([^\]|]+)', line)
            if m:
                path = m.group(1)
                # Safe filename extract (Path.stem breaks on ".0 中文" patterns)
                name = path.split("/")[-1] if "/" in path else path
                if name.endswith(".md"):
                    name = name[:-3]
                sections[current_section].add(name)

    return sections


def get_actual_files() -> dict[str, set[str]]:
    """Get actual wiki files → {type: {stem1, stem2, ...}}."""
    TYPE_MAP = {
        "concepts": "concepts",
        "entities": "entities",
        "sources": "sources",
        "analyses": "analyses",
        "分析和综述": "analyses",
    }

    actual = {}
    wiki_dir = VAULT_ROOT / "zhishiku/wiki"
    for subdir in ["concepts", "entities", "sources", "analyses"]:
        d = wiki_dir / subdir
        if d.exists():
            section_key = subdir
            actual[section_key] = {f.stem for f in d.glob("*.md")}
    return actual


def main():
    parser = argparse.ArgumentParser(description="Index 同步检查")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    index_entries = parse_index_entries()
    actual = get_actual_files()

    # Normalize: index can have different section names
    # Map "分析和综述" → "analyses"
    index_normalized = {}
    rename = {"分析和综述": "analyses"}
    for k, v in index_entries.items():
        index_normalized[rename.get(k, k)] = v

    # Bidirectional diff
    unlisted = {}  # files not in index
    broken_refs = {}  # index entries without files

    for section in set(list(index_normalized.keys()) + list(actual.keys())):
        idx_set = index_normalized.get(section, set())
        act_set = actual.get(section, set())

        unlisted_files = act_set - idx_set
        broken = idx_set - act_set

        if unlisted_files:
            unlisted[section] = sorted(unlisted_files)
        if broken:
            broken_refs[section] = sorted(broken)

    result = {
        "index_sections": {k: len(v) for k, v in index_normalized.items()},
        "actual_files": {k: len(v) for k, v in actual.items()},
        "unlisted": unlisted,
        "broken_refs": broken_refs,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for section in sorted(set(actual.keys())):
            act = len(actual.get(section, set()))
            idx = len(index_normalized.get(section, set()))
            print(f"  {section}: index={idx}, actual={act}")
        if unlisted:
            for sec, files in unlisted.items():
                print(f"\n❌ {sec} 未列入 index ({len(files)}):")
                for f in files[:5]:
                    print(f"  - {f}")
                if len(files) > 5:
                    print(f"  ... {len(files) - 5} more")
        else:
            print("\n✅ 所有文件已列入 index")
        if broken_refs:
            for sec, files in broken_refs.items():
                print(f"\n❌ {sec} index 指向不存在文件 ({len(files)}):")
                for f in files[:5]:
                    print(f"  - {f}")
        else:
            print("✅ index 无断引用")


if __name__ == "__main__":
    main()
