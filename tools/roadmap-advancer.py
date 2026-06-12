#!/usr/bin/env python3
"""Roadmap 推进器 — 检测昨日日记是否完成当前 roadmap 任务，自动推进。
用法：
  python tools/roadmap-advancer.py --file journal/daily/2026-06-11.md
  python tools/roadmap-advancer.py --json
"""
import sys, io, re, json, argparse
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import VAULT_ROOT, JOURNAL_DIR, read_frontmatter


def parse_journal_tasks(filepath: Path) -> list[str]:
    """Extract completed branch task descriptions from journal."""
    text = filepath.read_text(encoding="utf-8", errors="ignore")
    tasks = []
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("- [x]") or "🔵" not in stripped:
            continue
        content = stripped[5:].strip()
        content = re.sub(r'^🔵\s*支线\d*[：:]\s*', '', content)
        tasks.append(content)
    return tasks


def advance_python_roadmap(tasks: list[str], journal_date: str) -> dict | None:
    """Check and advance phase0-python roadmap."""
    roadmap = VAULT_ROOT / "learning/phase0-python/roadmap.md"
    if not roadmap.exists():
        return None

    fm = read_frontmatter(roadmap)
    if not fm:
        return None

    current = str(fm.get("current_task", ""))
    next_task = str(fm.get("next_task", ""))

    # Idempotency
    last_processed = str(fm.get("last_journal_processed", ""))
    if last_processed == journal_date:
        return {"roadmap": "phase0-python", "advanced": False, "current": current, "reason": f"日报 {journal_date} 已处理"}

    # Check if any completed task matches current_task
    matched = any(current in t for t in tasks)
    if not matched:
        return {"roadmap": "phase0-python", "advanced": False, "current": current, "reason": "任务未完成"}

    # Read body to find the next task after current
    text = roadmap.read_text(encoding="utf-8", errors="ignore")
    # Find all task headings like ### 1.2 运算符
    all_tasks = re.findall(r'###\s+(\d+\.\d+\S*\s+.+)', text)
    try:
        idx = next(i for i, t in enumerate(all_tasks) if current in t)
        new_next = all_tasks[idx + 1].strip() if idx + 1 < len(all_tasks) else "(终点)"
    except StopIteration:
        new_next = next_task

    # Write back
    parts = text.split("---", 2)
    if len(parts) >= 3:
        fm_text, body = parts[1], parts[2]
        new_fm = fm_text
        new_fm = re.sub(rf"current_task:.*", f'current_task: "{next_task}"', new_fm)
        new_fm = re.sub(rf"next_task:.*", f'next_task: "{new_next}"', new_fm)
        if re.search(r'^last_journal_processed:', new_fm, re.MULTILINE):
            new_fm = re.sub(r'^last_journal_processed:.*', f'last_journal_processed: {journal_date}', new_fm, flags=re.MULTILINE)
        else:
            new_fm = new_fm.rstrip() + f'\nlast_journal_processed: {journal_date}\n'
        roadmap.write_text(f"---{new_fm}---{body}", encoding="utf-8")

    return {
        "roadmap": "phase0-python",
        "advanced": True,
        "from": current,
        "to": next_task,
        "next": new_next,
    }


def advance_ai_roadmap(tasks: list[str], journal_date: str) -> dict | None:
    """Check and advance AI工程师 roadmap (body-based format)."""
    roadmap = VAULT_ROOT / "learning/AI工程师/roadmap.md"
    if not roadmap.exists():
        return None

    text = roadmap.read_text(encoding="utf-8", errors="ignore")

    # Parse progress section
    current_match = re.search(r'当前概念[：:]\s*(.+)', text)
    next_match = re.search(r'下一个概念[：:]\s*(.+)', text)
    if not current_match:
        return None

    current = current_match.group(1).strip()
    next_concept = next_match.group(1).strip() if next_match else ""

    # Idempotency
    last_processed_match = re.search(r'上次处理日报[：:]\s*(.+)', text)
    if last_processed_match and last_processed_match.group(1).strip() == journal_date:
        return {"roadmap": "AI工程师", "advanced": False, "current": current, "reason": f"日报 {journal_date} 已处理"}

    # Check if completed
    matched = any(current in t for t in tasks)
    if not matched:
        return {"roadmap": "AI工程师", "advanced": False, "current": current, "reason": "任务未完成"}

    # Find next concept from body
    concept_list = re.findall(r'^\d+\.\s*(.+)', text, re.MULTILINE)
    try:
        idx = next(i for i, c in enumerate(concept_list) if current in c)
        new_next = concept_list[idx + 1].strip() if idx + 1 < len(concept_list) else "(终点)"
    except StopIteration:
        new_next = next_concept

    # Update progress section
    new_text = text
    new_text = re.sub(r'当前概念[：:].*', f'当前概念：{next_concept}', new_text)
    new_text = re.sub(r'下一个概念[：:].*', f'下一个概念：{new_next}', new_text)
    if re.search(r'上次处理日报[：:]', new_text):
        new_text = re.sub(r'上次处理日报[：:].*', f'上次处理日报：{journal_date}', new_text)
    else:
        new_text = new_text.rstrip() + f'\n上次处理日报：{journal_date}\n'
    roadmap.write_text(new_text, encoding="utf-8")

    return {
        "roadmap": "AI工程师",
        "advanced": True,
        "from": current,
        "to": next_concept,
        "next": new_next,
    }


def main():
    parser = argparse.ArgumentParser(description="Roadmap 推进器")
    parser.add_argument("--file", default=None, help="日报路径（默认昨天）")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.file:
        jf = VAULT_ROOT / args.file
    else:
        yesterday = date.today() - timedelta(days=1)
        jf = JOURNAL_DIR / f"{yesterday.isoformat()}.md"

    if not jf.exists():
        print(f"ERROR: Journal not found: {jf}", file=sys.stderr)
        sys.exit(1)

    tasks = parse_journal_tasks(jf)

    # Idempotency: check if this journal was already processed
    journal_date = jf.stem
    results = []

    for advance_fn in [advance_python_roadmap, advance_ai_roadmap]:
        r = advance_fn(tasks, journal_date)
        if r:
            results.append(r)

    if not results:
        print("No roadmaps found to advance", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if r.get("advanced"):
                print(f"✅ {r['roadmap']}: {r['from']} → {r['to']} (next: {r['next']})")
            else:
                print(f"⏸️  {r['roadmap']}: {r['current']} 未完成")


if __name__ == "__main__":
    main()
