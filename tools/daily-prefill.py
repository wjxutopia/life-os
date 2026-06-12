#!/usr/bin/env python3
"""日报预填充器 — 读取系统状态+复习调度，生成预填日报。
用法：
  python tools/daily-prefill.py --json       # JSON 输出（LLM 消费）
  python tools/daily-prefill.py --create     # 创建日报文件
"""
import sys, json, argparse, io, re
from pathlib import Path
from datetime import date, timedelta

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import VAULT_ROOT, SYSTEM_STATE, JOURNAL_DIR, read_frontmatter
from shared.formulas import combo_multiplier, calc_level

# Import review scheduler internally
from review_scheduler import scan_concepts


def get_system_state():
    fm = read_frontmatter(SYSTEM_STATE)
    if not fm:
        return None
    return {
        "xp": fm.get("xp", 0),
        "level": fm.get("level", 1),
        "total_xp": fm.get("total_xp", 0),
        "combo": fm.get("combo", 0),
        "max_combo": fm.get("max_combo", 0),
        "dead": fm.get("dead", False),
        "habits": fm.get("habits", []),
        "bosses": [b for b in fm.get("bosses", []) if isinstance(b, dict) and b.get("status") != "归档"],
        "drops_today": fm.get("drops_today", ""),
    }


def get_roadmap_task():
    """Get current task from phase0-python roadmap."""
    roadmap = VAULT_ROOT / "learning/phase0-python/roadmap.md"
    if not roadmap.exists():
        return None
    fm = read_frontmatter(roadmap)
    if not fm:
        return None
    status = fm.get("status", "")
    if status == "done":
        return None
    return fm.get("current_task", None)


def derive_mit() -> str:
    """Auto-derive MIT from roadmap current_task."""
    # Check Python roadmap
    py = VAULT_ROOT / "learning/phase0-python/roadmap.md"
    if py.exists():
        fm = read_frontmatter(py)
        if fm and fm.get("status") != "done":
            ct = fm.get("current_task", "")
            if ct:
                return f"Python 学习：{ct}"
    # Check AI roadmap
    ai = VAULT_ROOT / "learning/AI工程师/roadmap.md"
    if ai.exists():
        text = ai.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'当前概念[：:]\s*(.+)', text)
        if m:
            return f"AI工程师 学习：{m.group(1).strip()}"
    return ""


def generate_journal(date_str: str, state: dict, review_data: list[dict]) -> str:
    """Generate pre-filled journal markdown. review_data is pre-scanned."""
    day_names = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    d = date.fromisoformat(date_str)
    day_name = day_names[d.weekday()]

    lines = []
    lines.append("---")
    lines.append(f'title: "{date_str}"')
    lines.append(f"date: {date_str}")
    lines.append("type: daily")
    lines.append(f"day: {day_name}")
    lines.append("tasks_completed: 0")
    lines.append("xp_earned: 0")
    lines.append("combo_today: 0")
    lines.append('boss_updates: ""')
    lines.append("tags:")
    lines.append("  - journal")
    lines.append("---")
    lines.append("")
    lines.append("# 🎯 今日目标")
    lines.append("")

    # MIT auto-derived from roadmap
    mit = derive_mit()
    lines.append(f"- [ ] 🔴 主线：{mit}")
    lines.append("")

    # Due reviews as branches (no limit)
    due = [c for c in review_data if c["urgency"] in ("overdue", "new")]
    branch_n = 1
    for c in sorted(due, key=lambda x: -x["days_overdue"]):
        overdue_str = f"超期{c['days_overdue']}天" if c["urgency"] == "overdue" else "新概念"
        lines.append(f"- [ ] 🔵 支线{branch_n}：复习 [{c['domain']}]「{c['title']}」（{overdue_str}，mastery {c['mastery']}）")
        branch_n += 1

    # Boss tasks
    for boss in state.get("bosses", []):
        phase = boss.get("phase", 1)
        phase_names = boss.get("phase_names", ["侦察", "交战", "斩杀", "归档"])
        phase_name = phase_names[phase - 1] if phase <= len(phase_names) else str(phase)
        lines.append(f"- [ ] 🔵 支线{branch_n}：{boss['name']} — {phase_name}阶段推进")
        branch_n += 1

    # Python roadmap task
    roadmap_task = get_roadmap_task()
    if roadmap_task:
        lines.append(f"- [ ] 🔵 支线{branch_n}：Python — {roadmap_task}")
        branch_n += 1

    lines.append("")

    # Habits
    lines.append("## ⚪ 日常习惯")
    lines.append("")
    for h in state.get("habits", []):
        lines.append(f"- [ ] ⚪ {h}")
    lines.append("")

    # Remaining sections
    lines.append("## 📖 学习记录")
    lines.append("")
    lines.append("## 🚀 项目记录")
    lines.append("")
    lines.append("## 🤖 军师日报")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="日报预填充器")
    parser.add_argument("--date", default=None, help="日期 YYYY-MM-DD（默认今天）")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--create", action="store_true")
    parser.add_argument("--force", action="store_true", help="覆盖已存在的日报")
    args = parser.parse_args()

    date_str = args.date or date.today().isoformat()
    state = get_system_state()

    if not state:
        print("ERROR: Cannot read system state", file=sys.stderr)
        sys.exit(1)

    combo = state["combo"]
    mult = combo_multiplier(combo)

    # Get due reviews (scan once, reuse)
    concepts = scan_concepts()
    due_reviews = [c for c in concepts if c["urgency"] in ("overdue", "new")]
    upcoming_reviews = [c for c in concepts if c["urgency"] == "upcoming"]

    if args.json:
        output = {
            "date": date_str,
            "combo": {"current": combo, "multiplier": mult},
            "level": state["level"],
            "total_xp": state["total_xp"],
            "habits": state["habits"],
            "mit": derive_mit(),
            "active_bosses": [
                {"name": b["name"], "enemy_name": b.get("enemy_name", ""),
                 "phase": b.get("phase", 1), "xp_reward": b.get("xp_reward", 0)}
                for b in state["bosses"]
            ],
            "due_reviews": due_reviews,
            "upcoming_reviews": upcoming_reviews,
            "roadmap_task": get_roadmap_task(),
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
        return

    if args.create:
        jf = JOURNAL_DIR / f"{date_str}.md"
        existed = jf.exists()
        content = generate_journal(date_str, state, concepts)
        jf.write_text(content, encoding="utf-8")
        action = "Overwrote" if existed else "Created"
        print(f"{action} {jf.relative_to(VAULT_ROOT)}")

    # Default: print summary
    print(f"[{date_str}] Combo:{combo}(x{mult}) Lv:{state['level']} XP:{state['total_xp']} | Due:{len(due_reviews)} Upcoming:{len(upcoming_reviews)} Boss:{len(state['bosses'])}")


if __name__ == "__main__":
    main()
