#!/usr/bin/env python3
"""Concept 文件更新 — 精确修改 frontmatter 的 mastery/last_review/status。
用法：
  python tools/concept-update.py --file "learning/AI工程师/concepts/01_AI全景定位.md" --mastery 2 --review
  python tools/concept-update.py --file "..." --status mastering
  python tools/concept-update.py --file "..." --mastery 3 --status mastered --review
"""
import sys, re, argparse, io
from pathlib import Path
from datetime import date

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import VAULT_ROOT


def update_concept(filepath: Path, mastery: int = None, status: str = None, review: bool = False) -> int:
    """Update concept frontmatter. Returns number of changes."""
    text = filepath.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        print(f"ERROR: No frontmatter: {filepath}", file=sys.stderr)
        return 0

    fm_text, body = parts[1], parts[2]
    changes = 0
    today = date.today().isoformat()

    if mastery is not None:
        fm_text = re.sub(r'^mastery:\s*\d+', f'mastery: {mastery}', fm_text, flags=re.MULTILINE)
        changes += 1

    if status is not None:
        fm_text = re.sub(r'^status:\s*\w+', f'status: {status}', fm_text, flags=re.MULTILINE)
        changes += 1

    if review:
        fm_text = re.sub(r'^last_review:.*', f'last_review: {today}', fm_text, flags=re.MULTILINE)
        changes += 1

    if changes:
        new_text = f"---{fm_text}---{body}"
        filepath.write_text(new_text, encoding="utf-8")
    return changes


def main():
    parser = argparse.ArgumentParser(description="Concept 文件更新")
    parser.add_argument("--file", required=True, help="concept 文件路径")
    parser.add_argument("--mastery", type=int, default=None, help="新 mastery 值 (0-4)")
    parser.add_argument("--status", default=None, help="新 status 值")
    parser.add_argument("--review", action="store_true", help="更新 last_review 为今天")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    fp = VAULT_ROOT / args.file
    if not fp.exists():
        print(f"ERROR: File not found: {fp}", file=sys.stderr)
        sys.exit(1)

    if args.dry_run:
        text = fp.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) >= 3:
            fm = parts[1]
            if args.mastery is not None:
                fm = re.sub(r'^mastery:\s*\d+', f'mastery: {args.mastery}', fm, flags=re.MULTILINE)
            if args.status is not None:
                fm = re.sub(r'^status:\s*\w+', f'status: {args.status}', fm, flags=re.MULTILINE)
            if args.review:
                fm = re.sub(r'^last_review:.*', f'last_review: {date.today().isoformat()}', fm, flags=re.MULTILINE)
            print(fm)
        return

    n = update_concept(fp, args.mastery, args.status, args.review)
    if n:
        rel = str(fp.relative_to(VAULT_ROOT)).replace("\\", "/")
        print(f"Updated {rel}: {n} changes")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
