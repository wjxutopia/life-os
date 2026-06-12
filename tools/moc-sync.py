#!/usr/bin/env python3
"""MOC 概念计数同步 — 检查 MOC 阶段表的数字是否与实际文件数一致。
用法：
  python tools/moc-sync.py --json
  python tools/moc-sync.py --fix
"""
import sys, io, re, json, argparse
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import find_md_files, parse_frontmatter, LEARNING_ROOT, VAULT_ROOT


def parse_moc_phase_table(moc_path: Path) -> list[tuple[str, int]]:
    """Parse MOC phase table → [(phase_name, declared_count), ...]."""
    text = moc_path.read_text(encoding="utf-8", errors="ignore")
    phases = []
    for m in re.finditer(r'\|\s*([一二三四五六七八九十]+)\s*\|\s*[^|]+\|\s*(\d+)\s*\|', text):
        phase_cn = m.group(1)
        count = int(m.group(2))
        phases.append((phase_cn, count))
    return phases


def count_actual_concepts(domain_path: Path) -> dict[int, int]:
    """Count concepts per phase → {phase_number: count}."""
    CN_TO_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6}
    concepts_dir = domain_path / "concepts"
    if not concepts_dir.exists():
        return {}

    counts = defaultdict(int)
    for f in concepts_dir.glob("*.md"):
        fm_data, _, _ = parse_frontmatter(f.read_text(encoding="utf-8", errors="ignore"))
        if not fm_data:
            continue
        phase = fm_data.get("phase")
        if phase is not None:
            try:
                counts[int(phase)] += 1
            except (ValueError, TypeError):
                pass
    return dict(counts)


def main():
    parser = argparse.ArgumentParser(description="MOC 概念计数同步")
    parser.add_argument("--domain", default=None)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()

    CN_TO_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6}
    NUM_TO_CN = {v: k for k, v in CN_TO_NUM.items()}

    # Find all MOC files
    mocs = list(LEARNING_ROOT.rglob("* MOC.md"))
    if args.domain:
        mocs = [m for m in mocs if args.domain in str(m)]

    results = []
    for moc in sorted(mocs):
        domain_dir = moc.parent
        declared = parse_moc_phase_table(moc)
        actual = count_actual_concepts(domain_dir)

        mismatches = []
        for phase_cn, declared_count in declared:
            phase_num = CN_TO_NUM.get(phase_cn)
            if phase_num is None:
                continue
            actual_count = actual.get(phase_num, 0)
            if declared_count != actual_count:
                mismatches.append({
                    "phase": phase_cn,
                    "phase_num": phase_num,
                    "declared": declared_count,
                    "actual": actual_count,
                })

        if mismatches:
            domain_name = moc.parent.name
            results.append({
                "moc": str(moc.relative_to(VAULT_ROOT)).replace("\\", "/"),
                "domain": domain_name,
                "mismatches": mismatches,
            })

            # Auto-fix
            if args.fix:
                text = moc.read_text(encoding="utf-8", errors="ignore")
                for mm in mismatches:
                    text = re.sub(
                        rf'(\|\s*{mm["phase"]}\s*\|\s*[^|]+\|\s*){mm["declared"]}(\s*\|)',
                        rf'\g<1>{mm["actual"]}\g<2>',
                        text
                    )
                moc.write_text(text, encoding="utf-8")

    if args.json:
        print(json.dumps({"results": results}, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("✅ 所有 MOC 阶段计数与实际一致")
        for r in results:
            print(f"\n{r['moc']}:")
            for mm in r["mismatches"]:
                print(f"  阶段{mm['phase']}: 声明 {mm['declared']} ≠ 实际 {mm['actual']}")


if __name__ == "__main__":
    main()
