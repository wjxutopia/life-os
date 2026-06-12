#!/usr/bin/env python3
"""元数据校验器 — 检查 learning/ concept frontmatter 合规性。
用法：
  python tools/metadata-validator.py               # 全量校验
  python tools/metadata-validator.py --domain AI工程师
  python tools/metadata-validator.py --json
  python tools/metadata-validator.py --fix          # 自动修简单问题
"""
import sys, io, json, argparse
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).parent))

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from shared.vault_utils import find_md_files, parse_frontmatter, LEARNING_ROOT, VAULT_ROOT

# ── Schema ──
VALID_STATUS = {"new", "mastering", "mastered", "review"}
VALID_MASTERY = {0, 1, 2, 3, 4}
VALID_CREDIBILITY = {"green", "yellow", "orange", "red"}
VALID_DOMAINS = {"AI工程师", "两性社交", "分镜技法", "导演基础", "网文创作"}

KNOWN_TAGS = {
    "#叙事基础", "#叙事技法", "#故事结构", "#人物设计", "#世界观",
    "#学习方法", "#实战训练", "#生产流程",
    "#影像语法", "#视觉设计", "#分镜语言", "#场面调度", "#镜头运动",
    "#连续性规则", "#表演指导", "#声音设计", "#AI工具链",
    "#爽点设计", "#章节工程", "#开篇部署", "#长篇管理", "#平台运营",
    "#心态建设", "#沟通技法", "#心理认知", "#关系推进", "#防御识别",
    "#AI原理", "#提示工程", "#Agent工程", "#模型训练", "#多模态",
}


def make_issue(scanner, severity, filepath, message, field=None):
    return {"scanner": scanner, "severity": severity, "file": filepath, "message": message, "field": field}


def validate_concept(filepath: Path) -> list[dict]:
    """Validate a single concept file. Returns list of issues."""
    text = filepath.read_text(encoding="utf-8", errors="ignore")
    fm, body, err = parse_frontmatter(text)
    rel = str(filepath.relative_to(VAULT_ROOT)).replace("\\", "/")
    issues = []

    if err:
        issues.append(make_issue("metadata", "error", rel, f"Frontmatter 解析失败: {err}"))
        return issues
    if not fm:
        issues.append(make_issue("metadata", "error", rel, "缺少 frontmatter"))
        return issues

    # Required fields
    for field in ["title", "status", "mastery", "domain", "credibility", "tags"]:
        if field not in fm or fm[field] is None:
            issues.append(make_issue("metadata", "error", rel, f"缺少必填字段: {field}", field))
    if issues:
        return issues  # Stop if critical fields missing

    # Status
    status = str(fm["status"])
    if status not in VALID_STATUS:
        issues.append(make_issue("metadata", "error", rel, f"status 无效: '{status}'，有效值: {VALID_STATUS}", "status"))

    # Mastery
    mastery = fm.get("mastery")
    try:
        mastery = int(mastery)
    except (TypeError, ValueError):
        issues.append(make_issue("metadata", "error", rel, f"mastery 无效: {mastery}", "mastery"))
        mastery = 0
    if mastery not in VALID_MASTERY:
        issues.append(make_issue("metadata", "error", rel, f"mastery 超范围: {mastery}", "mastery"))

    # Mastery consistency
    if status == "new" and mastery != 0:
        issues.append(make_issue("metadata", "warning", rel, f"status=new 但 mastery={mastery} (预期 0)", "mastery"))
    if status == "mastered" and mastery < 1:
        issues.append(make_issue("metadata", "warning", rel, f"status=mastered 但 mastery={mastery} (预期 >=1)", "mastery"))

    # Domain
    domain = str(fm["domain"])
    if domain not in VALID_DOMAINS:
        issues.append(make_issue("metadata", "error", rel, f"domain 未知: '{domain}'", "domain"))

    # Credibility
    cred = str(fm["credibility"])
    if cred not in VALID_CREDIBILITY:
        issues.append(make_issue("metadata", "error", rel, f"credibility 无效: '{cred}'", "credibility"))

    # Tags
    tags = fm.get("tags", [])
    if not isinstance(tags, list):
        tags = [str(tags)]
    for tag in tags:
        tag_str = str(tag).strip()
        # Normalize: both with and without # should work
        tag_no_prefix = tag_str.lstrip("#")
        tag_with_prefix = f"#{tag_no_prefix}"
        if tag_with_prefix not in KNOWN_TAGS and tag_no_prefix not in KNOWN_TAGS:
            issues.append(make_issue("metadata", "warning", rel, f"tag 不在注册表中: {tag_str}", "tags"))

    # last_review consistency
    if status in ("mastered", "review") and "last_review" not in fm:
        issues.append(make_issue("metadata", "warning", rel, f"status={status} 但缺少 last_review", "last_review"))

    # Date format check
    for date_field in ["created", "last_review"]:
        val = fm.get(date_field)
        if val is None:
            continue
        try:
            from datetime import datetime
            datetime.strptime(str(val)[:10], "%Y-%m-%d")
        except ValueError:
            issues.append(make_issue("metadata", "error", rel, f"{date_field} 日期格式无效: '{val}'", date_field))

    return issues


def apply_fix(filepath: Path, issues: list[dict]) -> int:
    """Apply auto-fixes. Returns number of fixes applied."""
    text = filepath.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        return 0
    fm_text, body = parts[1], parts[2]

    try:
        import yaml
        fm = yaml.safe_load(fm_text)
    except Exception:
        return 0
    if not isinstance(fm, dict):
        return 0

    fixed = 0
    for issue in issues:
        field = issue.get("field")
        if not field:
            continue

        if issue["message"].startswith("credibility 无效") or issue["message"].startswith("缺少必填字段: credibility"):
            fm["credibility"] = "yellow"
            fixed += 1
        elif issue["message"].startswith("缺少必填字段"):
            continue  # Can't auto-fix missing title/status etc.
        elif "last_review" in issue["message"]:
            fm["last_review"] = str(fm.get("created", date.today().isoformat()))
            fixed += 1

    if fixed > 0:
        new_fm = yaml.dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, indent=2)
        new_text = f"---\n{new_fm.strip()}\n---{body}"
        filepath.write_text(new_text, encoding="utf-8")
    return fixed


def main():
    parser = argparse.ArgumentParser(description="元数据校验器")
    parser.add_argument("--domain", default=None, help="限定领域")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()

    search_dir = LEARNING_ROOT / args.domain / "concepts" if args.domain else LEARNING_ROOT
    all_files = find_md_files(search_dir)

    # Filter to concept files only
    concept_files = []
    for f in all_files:
        rel = str(f).replace("\\", "/")
        if "/concepts/" in rel:
            concept_files.append(f)

    all_issues = []
    for f in sorted(concept_files):
        issues = validate_concept(f)
        all_issues.extend(issues)

    # Group by severity
    errors = [i for i in all_issues if i["severity"] == "error"]
    warnings = [i for i in all_issues if i["severity"] == "warning"]

    if args.json:
        print(json.dumps({
            "scanned": len(concept_files),
            "errors": len(errors),
            "warnings": len(warnings),
            "issues": all_issues,
        }, ensure_ascii=False, indent=2))
        return

    print(f"Scanned: {len(concept_files)} concepts  |  Errors: {len(errors)}  |  Warnings: {len(warnings)}")

    if not all_issues:
        print("All concepts pass validation.")
        return

    for issue in all_issues:
        sev = "ERR" if issue["severity"] == "error" else "WARN"
        print(f"  [{sev}] {issue['file']}: {issue['message']}")

    if args.fix:
        fixed_count = 0
        for f in set(i["file"] for i in all_issues):
            file_issues = [i for i in all_issues if i["file"] == f]
            fixed = apply_fix(Path(VAULT_ROOT / f), file_issues)
            fixed_count += fixed
        print(f"\nFixed: {fixed_count} issues")


if __name__ == "__main__":
    main()
