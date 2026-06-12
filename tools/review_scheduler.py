#!/usr/bin/env python3
"""复习调度器 — 扫描 learning/*/concepts/，计算到期待复习概念。
用法：
  python tools/review-scheduler.py              # 全部概念，含快到期的
  python tools/review-scheduler.py --due-only   # 只看到期的
  python tools/review-scheduler.py --json        # JSON 输出
"""
import sys, io, json, argparse
from pathlib import Path
from datetime import date, datetime, timedelta
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import find_md_files, parse_frontmatter, LEARNING_ROOT
from shared.formulas import review_interval, is_review_due, is_graduated

VALID_DOMAINS = {"AI工程师", "两性社交", "分镜技法", "导演基础", "网文创作"}


def scan_concepts(domain: str = None) -> list[dict]:
    """Scan all concept files and return review data."""
    search_dir = LEARNING_ROOT / domain / "concepts" if domain else LEARNING_ROOT
    files = find_md_files(search_dir)
    concepts = []

    for f in files:
        # Filter: only concepts/ subdir files (exclude lessons/, research/, etc.)
        rel = str(f.relative_to(LEARNING_ROOT if domain else search_dir)).replace("\\", "/")
        if "concepts/" not in rel and domain is None:
            continue
        if domain and f.parent.name != "concepts":
            continue

        text = f.read_text(encoding="utf-8", errors="ignore")
        fm, _, err = parse_frontmatter(text)
        if err or not fm:
            continue

        # Skip not-yet-started concepts
        status = str(fm.get("status", ""))
        mastery = fm.get("mastery")
        if mastery is None:
            mastery = 0
        if status == "new" and mastery == 0:
            continue

        # Extract dates
        last_review_str = fm.get("last_review")
        if not last_review_str:
            last_review_date = None
        else:
            try:
                last_review_str = str(last_review_str)[:10]
                last_review_date = datetime.strptime(last_review_str, "%Y-%m-%d").date()
            except ValueError:
                last_review_date = None

        concept_domain = str(fm.get("domain", "?"))
        interval = review_interval(mastery)

        # Determine status
        if last_review_date is None:
            urgency = "new"
            days_overdue = 999
            due_date_str = "从未复习"
        else:
            due_date = last_review_date + timedelta(days=interval)
            days_overdue = (date.today() - due_date).days
            due_date_str = due_date.isoformat()
            if is_graduated(last_review_date, mastery):
                urgency = "graduated"
            elif days_overdue >= 0:
                urgency = "overdue"
            elif days_overdue >= -2:
                urgency = "upcoming"
            else:
                continue  # Not urgent enough to show

        full_rel = str(f.relative_to(Path(".").resolve())).replace("\\", "/") if domain else str(f).replace("\\", "/")

        concepts.append({
            "file": full_rel.replace(str(Path(".").resolve()), "").lstrip("/").lstrip("\\") or full_rel,
            "title": str(fm.get("title", f.stem)),
            "domain": concept_domain,
            "mastery": mastery,
            "status": status,
            "last_review": last_review_str,
            "interval_days": interval,
            "due_date": due_date_str,
            "days_overdue": days_overdue,
            "urgency": urgency,
        })

    return concepts


def format_markdown(concepts: list[dict], due_only: bool) -> str:
    """Format as Markdown sorted by urgency."""
    by_domain = defaultdict(list)
    for c in concepts:
        by_domain[c["domain"]].append(c)

    lines = []
    for dom in sorted(by_domain.keys()):
        items = sorted(by_domain[dom], key=lambda x: (-x["days_overdue"], x["title"]))
        if not items:
            continue
        lines.append(f"\n### {dom} ({len(items)} 个)")
        for c in items:
            icon = {"overdue": "🔴", "upcoming": "🟡", "new": "🟢", "graduated": "⚪"}.get(c["urgency"], "⚪")
            overdue_str = f"超期 {c['days_overdue']} 天" if c["urgency"] == "overdue" else f"{c['days_overdue']} 天后到期"
            lines.append(f"- {icon} {c['title']} (mastery {c['mastery']}, {overdue_str}, 间隔 {c['interval_days']}d)")

    return "\n".join(lines) if lines else "✅ 无到期待复习概念"


def main():
    parser = argparse.ArgumentParser(description="复习调度器")
    parser.add_argument("--domain", default=None, help="限定领域")
    parser.add_argument("--due-only", action="store_true", help="仅显示已到期的")
    parser.add_argument("--lookahead", type=int, default=2, help="快到期的提前天数（默认 2）")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--md", action="store_true", help="Markdown 输出")
    args = parser.parse_args()

    all_concepts = scan_concepts(args.domain)

    # Filter
    if args.due_only:
        filtered = [c for c in all_concepts if c["urgency"] in ("overdue", "new")]
    else:
        filtered = [c for c in all_concepts if c["urgency"] in ("overdue", "new") or (c["urgency"] == "upcoming" and c["days_overdue"] >= -args.lookahead)]

    # Sort
    filtered.sort(key=lambda x: (-x["days_overdue"], x["domain"], x["title"]))

    if args.json:
        output = {
            "scanned": len(all_concepts),
            "due": len([c for c in filtered if c["urgency"] in ("overdue", "new")]),
            "upcoming": len([c for c in filtered if c["urgency"] == "upcoming"]),
            "concepts": filtered,
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    elif args.md:
        print(format_markdown(filtered, args.due_only))
    else:
        print(f"扫描: {len(all_concepts)} 概念  |  到期: {len([c for c in filtered if c['urgency'] in ('overdue','new')])}  |  快到: {len([c for c in filtered if c['urgency'] == 'upcoming'])}")
        print(format_markdown(filtered, args.due_only))


if __name__ == "__main__":
    main()
