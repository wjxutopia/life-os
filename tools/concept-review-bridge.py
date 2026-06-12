#!/usr/bin/env python3
"""概念复习桥接 — 日报里勾了复习任务 → 自动更新 concept mastery/last_review。
用法：
  python tools/concept-review-bridge.py --file journal/daily/2026-06-11.md --passed "AI全景定位"
  python tools/concept-review-bridge.py --file journal/... --passed "概念A" --passed "概念B" --failed "概念C"
  python tools/concept-review-bridge.py --file journal/... --auto    # 自动从支线文本匹配
"""
import sys, io, re, json, argparse
from pathlib import Path
from datetime import date

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import VAULT_ROOT, find_md_files, read_frontmatter


def find_concept_by_title(title: str) -> Path | None:
    """Find a concept file by fuzzy matching title/stem/aliases."""
    q = title.strip()
    q_lower = q.lower()
    candidates = []

    # Numeric shortcut: "概念3" or "概念 3" → match file starting with "03_"
    num_match = re.match(r'概念\s*(\d+)', q)
    num_prefix = f"{int(num_match.group(1)):02d}_" if num_match else None

    for f in find_md_files(VAULT_ROOT / "learning"):
        if "/concepts/" not in str(f).replace("\\", "/"):
            continue
        fm = read_frontmatter(f)
        if not fm:
            continue
        # Match: frontmatter title, file stem, aliases
        fm_title = str(fm.get("title", "")).lower()
        stem = f.stem.lower()
        aliases = [str(a).lower() for a in fm.get("aliases", []) if isinstance(fm.get("aliases"), list)]

        if num_prefix and stem.startswith(num_prefix):
            candidates.append((4, f))  # Numbered concept match (highest confidence)
        elif q_lower in fm_title or q_lower in stem:
            candidates.append((3, f))  # High confidence
        elif any(q_lower in a for a in aliases):
            candidates.append((2, f))  # Alias match
        elif any(w in stem for w in q_lower.split()):
            candidates.append((1, f))  # Word match

    if candidates:
        candidates.sort(key=lambda x: -x[0])
        # If multiple same-confidence matches (e.g. numeric 03_ across domains),
        # prefer the domain of the active Boss
        if len(candidates) > 1 and candidates[0][0] == candidates[1][0]:
            active_domain = _get_active_boss_domain()
            if active_domain:
                domain_candidates = [c for c in candidates if active_domain in str(c[1]).replace("\\", "/")]
                if domain_candidates:
                    return domain_candidates[0][1]
        return candidates[0][1]
    return None


def _get_active_boss_domain() -> str | None:
    """Extract domain from the first active boss name."""
    try:
        fm = read_frontmatter(VAULT_ROOT / "dashboard/系统状态.md")
        if not fm:
            return None
        bosses = fm.get("bosses", [])
        if not bosses:
            return None
        active = [b for b in bosses if b.get("status") == "active"]
        if not active:
            return None
        name = str(active[0].get("name", ""))
        # Boss name format: "AI工程师 全栈方案" → domain is "AI工程师"
        return name.split()[0] if name else None
    except Exception:
        return None


def update_mastery(filepath: Path, passed: bool, review_date: str) -> dict:
    """Update mastery and last_review. Idempotent: skips if already processed for this date.
    Returns change info. review_date should be YYYY-MM-DD from journal filename."""
    text = filepath.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {"error": "No frontmatter"}

    fm_text, body = parts[1], parts[2]

    # Read current values
    fm = read_frontmatter(filepath)
    if not fm:
        return {"error": "Parse failed"}

    # Idempotency: skip if this journal date already applied
    last_review = str(fm.get("last_review", ""))
    if last_review == review_date:
        return {"file": str(filepath.relative_to(VAULT_ROOT)).replace("\\", "/"),
                "skipped": True, "reason": f"已处理 {review_date}"}

    old_mastery = fm.get("mastery", 0)
    old_status = str(fm.get("status", ""))

    if passed:
        new_mastery = min(old_mastery + 1, 4)
        new_status = "mastered" if new_mastery >= 1 else old_status
    else:
        new_mastery = max(old_mastery - 1, 1)
        new_status = "review"

    # Regex update
    fm_text = re.sub(r'^mastery:\s*\d+', f'mastery: {new_mastery}', fm_text, flags=re.MULTILINE)
    fm_text = re.sub(r'^status:\s*\w+', f'status: {new_status}', fm_text, flags=re.MULTILINE)

    if last_review:
        fm_text = re.sub(r'^last_review:.*', f'last_review: {review_date}', fm_text, flags=re.MULTILINE)
    else:
        # No last_review field yet — append after status line
        fm_text = re.sub(r'(^status:.*)', rf'\1\nlast_review: {review_date}', fm_text, flags=re.MULTILINE)

    filepath.write_text(f"---{fm_text}---{body}", encoding="utf-8")
    return {
        "file": str(filepath.relative_to(VAULT_ROOT)).replace("\\", "/"),
        "mastery": f"{old_mastery}→{new_mastery}",
        "status": f"{old_status}→{new_status}",
        "passed": passed,
    }


def auto_extract_concepts(journal_path: Path) -> list[tuple[str, str]]:
    """Extract concept names from completed review tasks in journal."""
    text = journal_path.read_text(encoding="utf-8")
    concepts = []
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("- [x]") or "🔵" not in stripped:
            continue
        if "复习" not in stripped:
            continue
        # Try multiple extraction patterns
        # Pattern: 「概念名」
        m = re.search(r'「(.+?)」', stripped)
        if m:
            concepts.append((m.group(1), stripped))
            continue
        # Pattern: 复习概念 N
        m = re.search(r'复习概念\s*(\d+)', stripped)
        if m:
            concepts.append((f"概念{m.group(1)}", stripped))
            continue
        # Pattern: 重新费曼 XXX or 费曼 XXX
        m = re.search(r'费曼\s*(.+)', stripped)
        if m:
            concepts.append((m.group(1).strip(), stripped))
            continue
        # Fallback: whole text after 复习
        m = re.search(r'复习(.+)', stripped)
        if m:
            concepts.append((m.group(1).strip()[:30], stripped))
    return concepts


def main():
    parser = argparse.ArgumentParser(description="概念复习桥接")
    parser.add_argument("--file", required=True, help="日报路径")
    parser.add_argument("--passed", action="append", default=[], help="复习通过的概念名（可多次指定）")
    parser.add_argument("--failed", action="append", default=[], help="复习未过的概念名")
    parser.add_argument("--auto", action="store_true", help="自动从日报支线提取概念名（预览，不执行）")
    parser.add_argument("--apply", action="store_true", help="自动提取并全按通过应用（用于 /review 批处理）")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    jf = VAULT_ROOT / args.file
    if not jf.exists():
        print(f"ERROR: Journal not found: {jf}", file=sys.stderr)
        sys.exit(1)

    review_date = jf.stem  # YYYY-MM-DD from filename, NOT date.today()

    # Auto-extract + apply (for /review batch processing)
    if args.apply:
        auto = auto_extract_concepts(jf)
        if not auto:
            print("No review tasks detected in journal")
            return
        results = []
        for name, line in auto:
            fp = find_concept_by_title(name)
            if not fp:
                results.append({"concept": name, "error": "Not found"})
                continue
            if args.dry_run:
                results.append({"concept": name, "file": str(fp.relative_to(VAULT_ROOT)).replace("\\", "/"), "action": "passed", "dry_run": True})
            else:
                r = update_mastery(fp, passed=True, review_date=review_date)
                r["concept"] = name
                results.append(r)
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            passed_count = sum(1 for r in results if "mastery" in r)
            skipped_count = sum(1 for r in results if r.get("skipped"))
            for r in results:
                if "error" in r:
                    print(f"  ❌ {r['concept']}: {r['error']}")
                elif r.get("skipped"):
                    print(f"  ⏭️  {r['concept']}: {r['reason']}")
                elif r.get("dry_run"):
                    print(f"  🔍 {r['concept']} → {r['file']} ({r['action']})")
                else:
                    print(f"  ✅ {r['concept']}: mastery {r['mastery']}, {r['status']}")
            print(f"\nApplied: {passed_count}/{len(results)}  |  Skipped: {skipped_count}")
        return

    # Auto-extract from journal (preview only)
    if args.auto:
        auto = auto_extract_concepts(jf)
        print(f"Auto-detected {len(auto)} review tasks:")
        for name, line in auto:
            print(f"  {name}: {line[:60]}...")
        print("\nRun with --passed NAME --passed NAME to apply")
        return

    if not args.passed and not args.failed:
        print("Specify --passed or --failed concepts, or use --auto to detect", file=sys.stderr)
        sys.exit(1)

    results = []
    for name in args.passed:
        fp = find_concept_by_title(name)
        if not fp:
            results.append({"concept": name, "error": "Not found"})
            continue
        if args.dry_run:
            results.append({"concept": name, "file": str(fp.relative_to(VAULT_ROOT)).replace("\\", "/"), "action": "passed", "dry_run": True})
        else:
            r = update_mastery(fp, passed=True, review_date=review_date)
            r["concept"] = name
            results.append(r)

    for name in args.failed:
        fp = find_concept_by_title(name)
        if not fp:
            results.append({"concept": name, "error": "Not found"})
            continue
        if args.dry_run:
            results.append({"concept": name, "file": str(fp.relative_to(VAULT_ROOT)).replace("\\", "/"), "action": "failed", "dry_run": True})
        else:
            r = update_mastery(fp, passed=False, review_date=review_date)
            r["concept"] = name
            results.append(r)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if "error" in r:
                print(f"  ❌ {r['concept']}: {r['error']}")
            elif r.get("skipped"):
                print(f"  ⏭️  {r['concept']}: {r['reason']}")
            elif r.get("dry_run"):
                print(f"  🔍 {r['concept']} → {r['file']} ({r['action']})")
            else:
                print(f"  ✅ {r['concept']}: mastery {r['mastery']}, {r['status']}")


if __name__ == "__main__":
    main()
