#!/usr/bin/env python3
"""Vault Inspector — 本地 Obsidian vault 体检工具。
用法：
  python tools/vault-scan.py                     # 全量扫描
  python tools/vault-scan.py --scanner broken-links  # 指定扫描器
  python tools/vault-scan.py --scanner lint          # zhishiku 预筛
  python tools/vault-scan.py --md -o report.md       # Markdown 报告
"""

import re
import sys
import json
import time
from pathlib import Path
from collections import defaultdict

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import (
    VAULT_ROOT, EXCLUDE_DIRS, ATTACHMENT_EXTS, DOC_FILES,
    find_md_files, find_attachments, parse_frontmatter,
    extract_wikilinks, strip_code_blocks,
    build_file_index, resolve_link,
)


def scanner_broken_links(md_files: list[Path], attachments: list[Path]) -> list[dict]:
    """Scan for broken wikilinks."""
    issues = []
    file_index = build_file_index(md_files, attachments)

    seen = set()  # Dedup: (file, target)
    for f in md_files:
        if f.name in DOC_FILES:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        clean_text = strip_code_blocks(text)
        links = extract_wikilinks(clean_text)
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        for full_match, target, is_embed in links:
            resolved = resolve_link(target, f, file_index)
            if resolved is None:
                key = (rel, target)
                if key in seen:
                    continue
                seen.add(key)
                issues.append({
                    "scanner": "broken-links",
                    "severity": "error",
                    "file": rel,
                    "message": f"断链: {full_match}",
                    "target": target,
                    "is_embed": is_embed,
                })
    return issues


def scanner_orphan_attachments(md_files: list[Path], attachments: list[Path]) -> list[dict]:
    """Scan for attachments not referenced in any .md file."""
    issues = []
    all_text = ""
    for f in md_files:
        all_text += f.read_text(encoding="utf-8", errors="ignore") + "\n"

    for att in attachments:
        rel = str(att.relative_to(VAULT_ROOT)).replace("\\", "/")
        name = att.name
        stem = att.stem
        # Check if filename or stem appears in any markdown
        if name not in all_text and stem not in all_text:
            mtime = att.stat().st_mtime
            hours_old = (time.time() - mtime) / 3600
            severity = "warning" if hours_old > 24 else "info"
            issues.append({
                "scanner": "orphan-attachments",
                "severity": severity,
                "file": rel,
                "message": f"孤立附件: {name}",
            })
    return issues


def scanner_empty_notes(md_files: list[Path]) -> list[dict]:
    """Scan for notes with no meaningful content."""
    issues = []
    for f in md_files:
        if f.name in DOC_FILES:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        body = text
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) >= 3:
                body = parts[2]

        # Strip headings and whitespace
        cleaned = re.sub(r'^#+\s+.*$', '', body, flags=re.MULTILINE).strip()
        if not cleaned or cleaned == "":
            rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
            issues.append({
                "scanner": "empty-notes",
                "severity": "warning",
                "file": rel,
                "message": "空笔记（仅有 frontmatter / 标题）",
            })
    return issues


def scanner_duplicate_files(md_files: list[Path]) -> list[dict]:
    """Scan for files with the same name in different directories."""
    issues = []
    name_map = defaultdict(list)
    for f in md_files:
        name_map[f.name].append(f)

    for name, files in name_map.items():
        if len(files) > 1:
            for f in files:
                rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
                issues.append({
                    "scanner": "duplicate-files",
                    "severity": "info",
                    "file": rel,
                    "message": f"同名文件: {name}（共 {len(files)} 处）",
                })
    return issues


def scanner_frontmatter(md_files: list[Path]) -> list[dict]:
    """Scan for frontmatter issues."""
    issues = []
    type_values = defaultdict(set)

    for f in md_files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        data, _, error = parse_frontmatter(text)
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")

        if error:
            issues.append({
                "scanner": "frontmatter",
                "severity": "error",
                "file": rel,
                "message": error,
            })
            continue

        if data and "type" in data:
            type_values[str(data["type"])].add(rel)

    # Report type usage distribution
    if type_values:
        for t, files in sorted(type_values.items()):
            if len(files) <= 2:
                for rf in files:
                    issues.append({
                        "scanner": "frontmatter",
                        "severity": "info",
                        "file": rf,
                        "message": f"type: {t}（仅在 {len(files)} 个文件中使用，可能拼写错误或孤立类型）",
                    })

    return issues


def scanner_large_files(md_files: list[Path], threshold_kb: int = 500) -> list[dict]:
    """Scan for unusually large files."""
    issues = []
    for f in md_files:
        size_kb = f.stat().st_size / 1024
        if size_kb > threshold_kb:
            rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
            issues.append({
                "scanner": "large-files",
                "severity": "info",
                "file": rel,
                "message": f"大文件: {size_kb:.0f} KB",
                "size_kb": round(size_kb),
            })
    return issues


def scanner_stale(md_files: list[Path]) -> list[dict]:
    """Scan for wiki pages not updated in > 90 days."""
    issues = []
    now = time.time()
    cutoff = now - 90 * 24 * 3600
    for f in md_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        if not rel.startswith("zhishiku/wiki/"):
            continue
        data, _, _ = parse_frontmatter(f.read_text(encoding="utf-8", errors="ignore"))
        if not data or "updated" not in data:
            continue
        try:
            updated_str = str(data["updated"])
            t = time.mktime(time.strptime(updated_str[:10], "%Y-%m-%d"))
            if t < cutoff:
                days = int((now - t) / 86400)
                issues.append({
                    "scanner": "stale", "severity": "warning",
                    "file": rel, "message": f"超过 {days} 天未更新",
                })
        except (ValueError, OSError):
            pass
    return issues


def scanner_orphan(md_files: list[Path]) -> list[dict]:
    """Scan for wiki pages with zero inbound links."""
    # Build inbound link graph: target_path -> [source_paths]
    inbound = defaultdict(set)
    wiki_pages = set()
    for f in md_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        is_wiki = rel.startswith("zhishiku/wiki/")
        if is_wiki:
            wiki_pages.add(rel)
        if f.name in DOC_FILES:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        clean = strip_code_blocks(text)
        for _, target, _ in extract_wikilinks(clean):
            target = target.strip().rstrip("\\")
            # Only track links TO wiki pages
            if not target.startswith("wiki/"):
                continue
            # Resolve to full path (with zhishiku/ prefix)
            full = f"zhishiku/{target}"
            if not full.endswith(".md"):
                full += ".md"
            inbound[full].add(rel)

    issues = []
    for wp in sorted(wiki_pages):
        if wp not in inbound:
            # Skip index, log, glossary (they're structural)
            if any(wp.endswith(f"/{x}.md") for x in ["index", "log", "glossary"]):
                continue
            issues.append({
                "scanner": "orphan", "severity": "warning",
                "file": wp, "message": "无入链的孤立页面",
            })
    return issues


def scanner_sourceless(md_files: list[Path]) -> list[dict]:
    """Scan for wiki pages with empty or missing sources field."""
    issues = []
    for f in md_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        if not rel.startswith("zhishiku/wiki/"):
            continue
        if any(rel.endswith(f"/{x}.md") for x in ["index", "log", "glossary"]):
            continue
        data, _, _ = parse_frontmatter(f.read_text(encoding="utf-8", errors="ignore"))
        if not data:
            continue
        sources = data.get("sources")
        if sources is None or (isinstance(sources, list) and len(sources) == 0):
            issues.append({
                "scanner": "sourceless", "severity": "error",
                "file": rel, "message": "缺少 sources 字段或为空",
            })
    return issues


def scanner_confidence_inflation(md_files: list[Path]) -> list[dict]:
    """Scan for confidence:low pages referenced by 3+ medium+ pages."""
    # Step 1: Build confidence map for all wiki pages
    confidence_map = {}  # relpath -> confidence
    for f in md_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        if not rel.startswith("zhishiku/wiki/"):
            continue
        data, _, _ = parse_frontmatter(f.read_text(encoding="utf-8", errors="ignore"))
        if data and "confidence" in data:
            confidence_map[rel] = str(data["confidence"])

    # Step 2: For each low-confidence page, count medium+ references
    low_pages = {p for p, c in confidence_map.items() if c == "low"}
    ref_counts = defaultdict(int)  # low_page -> medium+ reference count

    for f in md_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        if f.name in DOC_FILES:
            continue
        # Only count references from medium+ pages
        source_conf = confidence_map.get(rel)
        # Non-wiki pages count as medium (user-written content)
        is_medium_plus = source_conf in ("medium", "high") or source_conf is None

        text = f.read_text(encoding="utf-8", errors="ignore")
        clean = strip_code_blocks(text)
        for _, target, _ in extract_wikilinks(clean):
            target = target.strip().rstrip("\\")
            if not target.startswith("wiki/"):
                continue
            full = f"zhishiku/{target}"
            if not full.endswith(".md"):
                full += ".md"
            # Check if target is a low-confidence page
            for low_path in low_pages:
                if full.lower() == low_path.lower():
                    if is_medium_plus:
                        ref_counts[low_path] += 1
                    break

    issues = []
    for low_path, count in ref_counts.items():
        if count >= 3:
            issues.append({
                "scanner": "confidence-inflation", "severity": "warning",
                "file": low_path,
                "message": f"confidence:low 但被 {count} 个 medium+ 页面引用，建议提升置信度或降低引用密度",
            })
    return issues


SCANNERS = {
    "broken-links": scanner_broken_links,
    "orphan-attachments": scanner_orphan_attachments,
    "empty-notes": scanner_empty_notes,
    "duplicate-files": scanner_duplicate_files,
    "frontmatter": scanner_frontmatter,
    "large-files": scanner_large_files,
    "stale": scanner_stale,
    "orphan": scanner_orphan,
    "sourceless": scanner_sourceless,
    "confidence-inflation": scanner_confidence_inflation,
}
# Shorthand ("lint") is excluded from default all-scanners run
COMPOUND_SCANNERS = {
    "lint": lambda *args: (
        scanner_stale(*args) + scanner_orphan(*args) +
        scanner_sourceless(*args) + scanner_confidence_inflation(*args)
    ),
}


def run_scan(scanner_names: list[str] | None = None) -> dict:
    """Run all scanners and return report dict."""
    start = time.time()
    all_scanners = dict(SCANNERS)
    all_scanners.update(COMPOUND_SCANNERS)

    if scanner_names is None:
        scanner_names = list(SCANNERS.keys())  # default: all individual, no compounds

    md_files = find_md_files(VAULT_ROOT)
    attachments = find_attachments(VAULT_ROOT)

    all_issues = []
    scanner_results = {}

    for name in scanner_names:
        if name not in all_scanners:
            print(f"未知扫描器: {name}", file=sys.stderr)
            continue
        try:
            fn = all_scanners[name]
            if name in ("orphan-attachments", "broken-links"):
                issues = fn(md_files, attachments)
            else:
                issues = fn(md_files)
            scanner_results[name] = len(issues)
            all_issues.extend(issues)
        except Exception as e:
            import traceback
            print(f"扫描器 {name} 异常: {e}", file=sys.stderr)
            traceback.print_exc()

    elapsed = time.time() - start

    severity_counts = defaultdict(int)
    for i in all_issues:
        severity_counts[i["severity"]] += 1

    return {
        "vault": str(VAULT_ROOT),
        "scanned_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "duration_ms": round(elapsed * 1000),
        "files_scanned": len(md_files),
        "attachments_scanned": len(attachments),
        "summary": {
            "total_issues": len(all_issues),
            "errors": severity_counts.get("error", 0),
            "warnings": severity_counts.get("warning", 0),
            "info": severity_counts.get("info", 0),
        },
        "scanner_results": scanner_results,
        "issues": all_issues,
    }


def format_markdown(report: dict) -> str:
    """Format report as Markdown."""
    lines = []
    lines.append(f"# Vault 体检报告")
    lines.append(f"")
    lines.append(f"**扫描时间**: {report['scanned_at']}  ")
    lines.append(f"**耗时**: {report['duration_ms']}ms  ")
    lines.append(f"**扫描文件**: {report['files_scanned']} 个 .md + {report['attachments_scanned']} 个附件")
    lines.append(f"")
    s = report["summary"]
    lines.append(f"| 严重度 | 数量 |")
    lines.append(f"|--------|------|")
    lines.append(f"| 🔴 错误 | {s['errors']} |")
    lines.append(f"| 🟡 警告 | {s['warnings']} |")
    lines.append(f"| 🔵 提示 | {s['info']} |")
    lines.append(f"| **总计** | **{s['total_issues']}** |")
    lines.append(f"")

    if report["issues"]:
        # Count per scanner from issues (handles compound scanners)
        scanner_counts = defaultdict(int)
        for i in report["issues"]:
            scanner_counts[i["scanner"]] += 1

        prev_scanner = None
        for issue in sorted(report["issues"], key=lambda x: (x["scanner"], x["severity"])):
            if issue["scanner"] != prev_scanner:
                prev_scanner = issue["scanner"]
                lines.append(f"")
                lines.append(f"## {issue['scanner']} ({scanner_counts[issue['scanner']]} 项)")
                lines.append(f"")
            icon = {"error": "🔴", "warning": "🟡", "info": "🔵"}.get(issue["severity"], "⚪")
            lines.append(f"- {icon} `{issue['file']}` — {issue['message']}")
    else:
        lines.append(f"> ✅ 未发现任何问题。Vault 健康。")

    return "\n".join(lines)


def format_terminal(report: dict) -> str:
    """Format report for terminal output."""
    lines = []
    lines.append(f"\033[1;36m═══ Vault 体检报告 ═══\033[0m")
    lines.append(f"扫描时间: {report['scanned_at']}  |  耗时: {report['duration_ms']}ms  |  扫描: {report['files_scanned']} 文件")
    s = report["summary"]
    lines.append(f"\033[31m错误: {s['errors']}\033[0m  \033[33m警告: {s['warnings']}\033[0m  \033[34m提示: {s['info']}\033[0m  \033[1m总计: {s['total_issues']}\033[0m")
    lines.append("")

    if report["issues"]:
        prev_scanner = None
        for issue in sorted(report["issues"], key=lambda x: (x["scanner"], x["severity"])):
            if issue["scanner"] != prev_scanner:
                prev_scanner = issue["scanner"]
                lines.append(f"\n\033[1m[{issue['scanner']}] ({report['scanner_results'].get(issue['scanner'], 0)} 项)\033[0m")
            color = {"error": "\033[31m", "warning": "\033[33m", "info": "\033[34m"}.get(issue["severity"], "")
            lines.append(f"  {color}{issue['file']}\033[0m — {issue['message']}")
    else:
        lines.append("\033[32m✅ 未发现任何问题。Vault 健康。\033[0m")

    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    import io

    # Fix Windows encoding for emoji output
    if sys.platform == "win32":
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Vault Inspector")
    parser.add_argument("--md", action="store_true", help="Markdown 格式输出")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    parser.add_argument("--output", "-o", default=None, help="输出到文件")
    parser.add_argument("--scanner", default=None, help="逗号分隔的扫描器列表，默认全部")
    parser.add_argument("--fail-on", default="none", choices=["any", "error", "warning", "none"],
                        help="发现问题时退出码非零")
    args = parser.parse_args()

    scanner_names = args.scanner.split(",") if args.scanner else None
    report = run_scan(scanner_names)

    if args.json:
        output = json.dumps(report, ensure_ascii=False, indent=2)
    elif args.md:
        output = format_markdown(report)
    else:
        output = format_terminal(report)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Report saved to {args.output}")
    else:
        print(output)

    # Exit code
    if args.fail_on == "any" and report["summary"]["total_issues"] > 0:
        sys.exit(1)
    elif args.fail_on == "error" and report["summary"]["errors"] > 0:
        sys.exit(1)
    elif args.fail_on == "warning" and report["summary"]["warnings"] > 0:
        sys.exit(1)
