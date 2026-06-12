#!/usr/bin/env python3
"""系统状态写入器 — 正则替换，不破坏 YAML 格式。
用法同前。
"""
import sys, re, argparse, io
from pathlib import Path
from datetime import date

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import SYSTEM_STATE
from shared.formulas import calc_level

ATOMIC_TMP = SYSTEM_STATE.with_suffix(".tmp")


def main():
    parser = argparse.ArgumentParser(description="系统状态写入器")
    parser.add_argument("--add-xp", type=int, default=0)
    parser.add_argument("--set-combo", type=int, default=None)
    parser.add_argument("--update-boss", default=None)
    parser.add_argument("--phase", type=int, default=None)
    parser.add_argument("--add-drop", default=None)
    parser.add_argument("--unlock-achievement", default=None)
    parser.add_argument("--mark-dead", action="store_true")
    parser.add_argument("--revive", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--journal-date", default=None, help="日报日期，用于幂等去重")
    args = parser.parse_args()

    text = SYSTEM_STATE.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        print("ERROR: No frontmatter", file=sys.stderr); sys.exit(1)

    fm_text, body = parts[1], parts[2]
    today = date.today().isoformat()

    # Parse current values for validation
    import yaml
    data = yaml.safe_load(fm_text) or {}

    # ── Idempotency check ──
    if args.add_xp and args.journal_date:
        last_processed = str(data.get("last_journal_processed", ""))
        if last_processed == args.journal_date:
            print(f"Skipped: journal {args.journal_date} already processed")
            return

    orig_total = data.get("total_xp", 0)

    # ── Apply mutations via regex (preserves formatting) ──

    if args.add_xp:
        new_xp = data.get("xp", 0) + args.add_xp
        new_total = orig_total + args.add_xp
        new_level = calc_level(new_total)
        fm_text = re.sub(r'^xp:\s*\d+', f'xp: {new_xp}', fm_text, flags=re.MULTILINE)
        fm_text = re.sub(r'^total_xp:\s*\d+', f'total_xp: {new_total}', fm_text, flags=re.MULTILINE)
        fm_text = re.sub(r'^level:\s*\d+', f'level: {new_level}', fm_text, flags=re.MULTILINE)
        # Record journal date for idempotency
        if args.journal_date:
            if re.search(r'^last_journal_processed:', fm_text, re.MULTILINE):
                fm_text = re.sub(r'^last_journal_processed:.*', f'last_journal_processed: {args.journal_date}', fm_text, flags=re.MULTILINE)
            else:
                fm_text = fm_text.rstrip() + f'\nlast_journal_processed: {args.journal_date}\n'

    if args.set_combo is not None:
        fm_text = re.sub(r'^combo:\s*\d+', f'combo: {args.set_combo}', fm_text, flags=re.MULTILINE)
        old_max = data.get("max_combo", 0)
        if args.set_combo > old_max:
            fm_text = re.sub(r'^max_combo:\s*\d+', f'max_combo: {args.set_combo}', fm_text, flags=re.MULTILINE)

    if args.update_boss and args.phase:
        # Find boss block and update phase
        pattern = rf'(\n  - name:\s*"{re.escape(args.update_boss)}"[^\n]*\n(?:    \w+:.*\n)*)    phase:\s*\d+'
        fm_text = re.sub(pattern, rf'\1    phase: {args.phase}', fm_text)
        if args.phase == 4:
            fm_text = re.sub(
                rf'(\n  - name:\s*"{re.escape(args.update_boss)}"[^\n]*\n(?:    \w+:.*\n)*)    status:\s*\w+',
                rf'\1    status: 归档', fm_text
            )

    if args.add_drop:
        fm_text = re.sub(r'^drops_today:.*', f'drops_today: "{args.add_drop}"', fm_text, flags=re.MULTILINE)

    if args.unlock_achievement:
        achievement_id = re.escape(args.unlock_achievement)
        fm_text = re.sub(
            rf'(\n  - id:\s*{achievement_id}.*\n(?:    \w+:.*\n)*)    unlocked:\s*false',
            rf'\1    unlocked: true', fm_text
        )
        fm_text = re.sub(
            rf'(\n  - id:\s*{achievement_id}.*\n(?:    \w+:.*\n)*)(    unlocked:\s*true\n)',
            rf'\1\2    unlocked_date: {today}\n', fm_text
        )

    if args.mark_dead:
        fm_text = re.sub(r'^dead:\s*false', 'dead: true', fm_text, flags=re.MULTILINE)
    if args.revive:
        fm_text = re.sub(r'^dead:\s*true', 'dead: false', fm_text, flags=re.MULTILINE)

    fm_text = re.sub(r'^updated:.*', f'updated: {today}', fm_text, flags=re.MULTILINE)

    new_text = f"---{fm_text}---{body}"

    if args.dry_run:
        print(fm_text.strip())
    else:
        ATOMIC_TMP.write_text(new_text, encoding="utf-8")
        ATOMIC_TMP.replace(SYSTEM_STATE)
        print(f"Updated 系统状态.md")


if __name__ == "__main__":
    main()
