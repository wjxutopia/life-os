#!/usr/bin/env python3
"""Ingest 去重检测 — 检查 raw 源是否已被摄入。
用法：
  python tools/ingest-dedup.py --raw "raw/articles/xxx.md"
  python tools/ingest-dedup.py --list-all               # 列出所有已摄入源
"""
import sys, io, re, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import VAULT_ROOT, read_frontmatter


def get_all_ingested_raws() -> dict[str, dict]:
    """Scan wiki/sources/ → {raw_path: source_page_info}."""
    ingested = {}
    sources_dir = VAULT_ROOT / "zhishiku/wiki/sources"
    if not sources_dir.exists():
        return ingested

    for f in sources_dir.glob("*.md"):
        fm = read_frontmatter(f)
        if not fm or fm.get("type") != "source":
            continue

        source_rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        # Parse nested sources field
        sources_list = fm.get("sources", [])
        if not isinstance(sources_list, list):
            continue

        for s in sources_list:
            if not isinstance(s, dict):
                continue
            raw_ref = s.get("raw", "")
            if not raw_ref:
                continue
            # Extract path from wikilink: [[raw/articles/xxx.md]] -> raw/articles/xxx.md
            m = re.match(r'\[\[([^\]]+)\]\]', str(raw_ref))
            if m:
                raw_path = m.group(1).strip().replace("\\", "/")
            else:
                raw_path = str(raw_ref).strip().replace("\\", "/")

            created_val = fm.get("created", "")
            ingested[raw_path] = {
                "source_page": source_rel,
                "title": str(fm.get("title", "")),
                "created": str(created_val)[:10] if created_val else "",
                "confidence": str(fm.get("confidence", "")),
            }

    return ingested


def find_uningested_raws() -> list[str]:
    """Find raw files that haven't been ingested."""
    ingested = get_all_ingested_raws()
    raw_dir = VAULT_ROOT / "zhishiku/raw"
    uningested = []

    for f in raw_dir.rglob("*.md"):
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        # Check if this raw file is referenced by any source page
        found = False
        for raw_path in ingested:
            if rel in raw_path or raw_path in rel or f.stem in raw_path:
                found = True
                break
        if not found:
            uningested.append(rel)

    return uningested


def main():
    parser = argparse.ArgumentParser(description="Ingest 去重检测")
    parser.add_argument("--raw", default=None, help="raw 文件路径")
    parser.add_argument("--list-all", action="store_true")
    parser.add_argument("--list-uningested", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    ingested = get_all_ingested_raws()

    if args.list_all:
        for raw_path, info in sorted(ingested.items()):
            print(f"  {raw_path} → {info['source_page']} ({info['created']})")
        print(f"\nTotal: {len(ingested)} ingested sources")
        return

    if args.list_uningested:
        uningested = find_uningested_raws()
        for u in sorted(uningested):
            print(f"  {u}")
        print(f"\nTotal: {len(uningested)} uningested raw files")
        return

    if args.raw:
        target = args.raw.replace("\\", "/")
        # Fuzzy match
        for raw_path, info in ingested.items():
            if target in raw_path or raw_path in target or Path(target).stem in Path(raw_path).stem:
                result = {"ingested": True, **info}
                if args.json:
                    print(json.dumps(result, ensure_ascii=False, indent=2))
                else:
                    print(f"✅ 已摄入: {info['source_page']} ({info['created']})")
                return

        result = {"ingested": False, "raw": target}
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"❌ 未摄入: {target}")
        return

    # Default: summary
    uningested = find_uningested_raws()
    print(f"已摄入: {len(ingested)} sources")
    print(f"未摄入: {len(uningested)} raw files")


if __name__ == "__main__":
    main()
