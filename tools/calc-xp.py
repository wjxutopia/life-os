#!/usr/bin/env python3
"""XP 结算器 — 解析日报 checkbox，计算经验值。
用法：
  python tools/calc-xp.py --file journal/daily/2026-06-11.md --combo 4
  python tools/calc-xp.py --file journal/daily/2026-06-11.md --combo 4 --update
  python tools/calc-xp.py --combo 4  # 自动找昨天日报
"""
import sys, re, json, argparse, io
from pathlib import Path
from datetime import date, timedelta

# Fix Windows GBK encoding for emoji output
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import VAULT_ROOT, JOURNAL_DIR, read_frontmatter
from shared.formulas import combo_multiplier, calc_daily_xp, MAIN_XP, BRANCH_XP, DAILY_XP


def parse_tasks(text: str) -> dict:
    """Parse checkbox tasks from journal body."""
    tasks = {"main": {"completed": 0, "total": 0}, "branch": {"completed": 0, "total": 0}, "daily": {"completed": 0, "total": 0}}
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("- ["):
            continue
        done = stripped[3:4] == "x" or stripped[3:4] == "X"
        content = stripped[5:].strip() if len(stripped) > 5 else ""

        if "🔴" in content:
            tasks["main"]["total"] += 1
            if done:
                tasks["main"]["completed"] += 1
        elif "🔵" in content:
            tasks["branch"]["total"] += 1
            if done:
                tasks["branch"]["completed"] += 1
        elif "⚪" in content:
            tasks["daily"]["total"] += 1
            if done:
                tasks["daily"]["completed"] += 1
    return tasks


def update_journal_frontmatter(filepath: Path, xp_data: dict, combo: int, tasks: dict) -> bool:
    """Write XP/combo/task counts back to journal frontmatter."""
    text = filepath.read_text(encoding="utf-8")
    if not text.startswith("---"):
        print("ERROR: Journal has no frontmatter", file=sys.stderr)
        return False
    parts = text.split("---", 2)
    if len(parts) < 3:
        return False
    fm, body = parts[1], parts[2]

    total_completed = tasks["main"]["completed"] + tasks["branch"]["completed"] + tasks["daily"]["completed"]
    new_fm = fm
    for key, val in [
        ("tasks_completed", str(total_completed)),
        ("xp_earned", str(xp_data["total"])),
        ("combo_today", str(combo)),
    ]:
        if re.search(rf"^{key}:", new_fm, re.MULTILINE):
            new_fm = re.sub(rf"^{key}:.*$", f"{key}: {val}", new_fm, flags=re.MULTILINE)
        else:
            new_fm = new_fm.rstrip() + f"\n{key}: {val}\n"

    new_text = f"---{new_fm}---{body}"
    filepath.write_text(new_text, encoding="utf-8")
    return True


def main():
    parser = argparse.ArgumentParser(description="XP 结算器")
    parser.add_argument("--file", default=None, help="日报文件路径（默认：昨天）")
    parser.add_argument("--combo", type=int, required=True, help="当前 combo 值（来自系统状态）")
    parser.add_argument("--update", action="store_true", help="写回 journal frontmatter")
    parser.add_argument("--json", action="store_true", help="JSON 输出")
    args = parser.parse_args()

    # Find journal file
    if args.file:
        jf = VAULT_ROOT / args.file
    else:
        yesterday = date.today() - timedelta(days=1)
        jf = JOURNAL_DIR / f"{yesterday.isoformat()}.md"
    if not jf.exists():
        print(f"ERROR: Journal not found: {jf}", file=sys.stderr)
        sys.exit(1)

    text = jf.read_text(encoding="utf-8")
    tasks = parse_tasks(text)
    fm = read_frontmatter(jf) or {}

    main_done = tasks["main"]["completed"] > 0
    xp = calc_daily_xp(main_done, tasks["branch"]["completed"], tasks["daily"]["completed"], args.combo)

    new_combo = args.combo + 1 if main_done else 0

    # Pre-built stat block for 军师日报
    stat_lines = [
        "| 类型 | 完成 | XP |",
        "|------|------|----|",
        f"| 🔴 主线 | {tasks['main']['completed']}/{tasks['main']['total']} | {xp['main']} |",
        f"| 🔵 支线 | {tasks['branch']['completed']}/{tasks['branch']['total']} | {xp['branch']} |",
        f"| ⚪ 日常 | {tasks['daily']['completed']}/{tasks['daily']['total']} | {xp['daily']} |",
        f"| **合计** | | **{xp['total']}** |",
        "",
        f"Combo: {args.combo}→{new_combo}" + (" 🔥 断连" if not main_done and args.combo > 0 else f" (×{xp['multiplier']})"),
    ]
    stat_block = "\n".join(stat_lines)

    result = {
        "file": str(jf.relative_to(VAULT_ROOT)).replace("\\", "/"),
        "date": str(fm.get("date", "")),
        "combo_before": args.combo,
        "combo_after": new_combo,
        "combo_broken": not main_done and args.combo > 0,
        "tasks": tasks,
        "xp": xp,
        "stat_block": stat_block,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"📅 {result['date']}  |  Combo: {args.combo}→{new_combo}  |  XP: {xp['total']}")
        print(f"  🔴 主线: {tasks['main']['completed']}/{tasks['main']['total']} → {xp['main']} XP (×{xp['multiplier']})")
        print(f"  🔵 支线: {tasks['branch']['completed']}/{tasks['branch']['total']} → {xp['branch']} XP")
        print(f"  ⚪ 日常: {tasks['daily']['completed']}/{tasks['daily']['total']} → {xp['daily']} XP")

    if args.update:
        if update_journal_frontmatter(jf, xp, new_combo, tasks):
            print(f"✅ Updated {result['file']}", file=sys.stderr)
        else:
            sys.exit(3)


if __name__ == "__main__":
    main()
