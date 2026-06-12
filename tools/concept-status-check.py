#!/usr/bin/env python3
"""Concept 状态一致性检查。
用法：
  python tools/concept-status-check.py --json
  python tools/concept-status-check.py --domain AI工程师
"""
import sys, io, json, argparse
from pathlib import Path
from datetime import date, datetime, timedelta

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import find_md_files, parse_frontmatter, LEARNING_ROOT, VAULT_ROOT


def check_concept(filepath: Path) -> list[dict]:
    """Check a concept file for status inconsistencies."""
    rel = str(filepath.relative_to(VAULT_ROOT)).replace("\\", "/")
    text = filepath.read_text(encoding="utf-8", errors="ignore")
    fm, _, err = parse_frontmatter(text)
    if err or not fm:
        return []

    issues = []
    status = str(fm.get("status", ""))
    mastery = fm.get("mastery")
    try:
        mastery = int(mastery) if mastery is not None else 0
    except (TypeError, ValueError):
        mastery = -1

    # Rule 1: status=new but mastery>0
    if status == "new" and mastery > 0:
        issues.append({"scanner": "status-check", "severity": "error", "file": rel,
                        "message": f"status=new 但 mastery={mastery}（预期 0）"})

    # Rule 2: status=mastered but mastery<1
    if status == "mastered" and mastery < 1:
        issues.append({"scanner": "status-check", "severity": "error", "file": rel,
                        "message": f"status=mastered 但 mastery={mastery}（预期 >=1）"})

    # Rule 3: status=mastered but no last_review
    if status in ("mastered", "review") and "last_review" not in fm:
        issues.append({"scanner": "status-check", "severity": "warning", "file": rel,
                        "message": f"status={status} 但缺少 last_review"})

    # Rule 4: mastery=4 and last_review >30d, still in active rotation
    if mastery >= 4 and "last_review" in fm:
        try:
            lr = datetime.strptime(str(fm["last_review"])[:10], "%Y-%m-%d").date()
            if (date.today() - lr).days > 30 and status not in ("new",):
                issues.append({"scanner": "status-check", "severity": "info", "file": rel,
                                "message": f"mastery=4 且 { (date.today() - lr).days } 天未复习，建议移出活跃旋转"})
        except ValueError:
            pass

    # Rule 5: status=review but mastery=0
    if status == "review" and mastery == 0:
        issues.append({"scanner": "status-check", "severity": "error", "file": rel,
                        "message": "status=review 但 mastery=0（矛盾）"})

    return issues


def main():
    parser = argparse.ArgumentParser(description="Concept 状态一致性检查")
    parser.add_argument("--domain", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    search_dir = LEARNING_ROOT / args.domain / "concepts" if args.domain else LEARNING_ROOT
    all_files = find_md_files(search_dir)
    concept_files = [f for f in all_files if "/concepts/" in str(f).replace("\\", "/")]

    all_issues = []
    for f in sorted(concept_files):
        all_issues.extend(check_concept(f))

    errors = [i for i in all_issues if i["severity"] == "error"]
    warnings = [i for i in all_issues if i["severity"] == "warning"]
    infos = [i for i in all_issues if i["severity"] == "info"]

    if args.json:
        print(json.dumps({
            "scanned": len(concept_files),
            "errors": len(errors), "warnings": len(warnings), "info": len(infos),
            "issues": all_issues,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"Scanned: {len(concept_files)} concepts  |  Errors: {len(errors)}  |  Warnings: {len(warnings)}  |  Info: {len(infos)}")
        for issue in all_issues:
            sev = {"error": "ERR", "warning": "WRN", "info": "INF"}.get(issue["severity"], "???")
            print(f"  [{sev}] {issue['file']}: {issue['message']}")
        if not all_issues:
            print("✅ All concepts consistent")


if __name__ == "__main__":
    main()
