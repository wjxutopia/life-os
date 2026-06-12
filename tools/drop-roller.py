#!/usr/bin/env python3
"""掉落掷骰器 — 替代 LLM 手动掷骰 + 概念匹配的确定性操作。
用法：
  python tools/drop-roller.py --file journal/daily/2026-06-12.md
  python tools/drop-roller.py --file journal/... --json
"""
import sys, io, re, json, random, argparse
from pathlib import Path
from datetime import date, timedelta

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from shared.vault_utils import VAULT_ROOT, JOURNAL_DIR, read_frontmatter, find_md_files
from shared.formulas import roll_dice

# Domain → zhishiku tag mapping (which zhishiku concepts are relevant to each learning domain)
DOMAIN_TAGS = {
    "AI工程师": {"#AI原理", "#提示工程", "#Agent工程", "#模型训练", "#多模态", "#AI工具链"},
    "网文创作": {"#叙事基础", "#叙事技法", "#故事结构", "#人物设计", "#世界观",
                 "#爽点设计", "#章节工程", "#开篇部署", "#长篇管理", "#平台运营", "#生产流程"},
    "导演基础": {"#影像语法", "#视觉设计", "#场面调度", "#镜头运动", "#表演指导",
                 "#声音设计", "#叙事基础", "#叙事技法", "#人物设计"},
    "分镜技法": {"#影像语法", "#视觉设计", "#分镜语言", "#场面调度", "#镜头运动",
                 "#连续性规则", "#表演指导"},
    "两性社交": {"#心态建设", "#沟通技法", "#心理认知", "#关系推进", "#防御识别"},
}
# Cross-domain tags — always relevant
CROSS_DOMAIN_TAGS = {"#学习方法", "#实战训练"}


def extract_domain_from_journal(filepath: Path) -> str | None:
    """Extract learning domain from journal content."""
    text = filepath.read_text(encoding="utf-8")
    # Method 1: MIT line "🔴 主线：AI工程师 学习：..." or "🔴 主线：Python 学习：..."
    for line in text.split("\n"):
        if "🔴" not in line or "主线" not in line:
            continue
        for domain in DOMAIN_TAGS:
            if domain in line:
                return domain
        if "Python" in line:
            return "AI工程师"  # Python is part of AI工程师
    # Method 2: Review task domain prefix
    for m in re.finditer(r'复习\s*\[(.+?)\]', text):
        domain = m.group(1).strip()
        if domain in DOMAIN_TAGS:
            return domain
    # Method 3: First active boss domain
    try:
        fm = read_frontmatter(VAULT_ROOT / "dashboard/系统状态.md")
        if fm:
            bosses = fm.get("bosses", [])
            for b in bosses:
                if isinstance(b, dict) and b.get("status") in ("active", None):
                    name = str(b.get("name", ""))
                    for domain in DOMAIN_TAGS:
                        if domain in name:
                            return domain
    except Exception:
        pass
    return None


def find_matching_concepts(domain: str) -> list[dict]:
    """Find zhishiku concepts matching domain tags."""
    relevant_tags = DOMAIN_TAGS.get(domain, set()) | CROSS_DOMAIN_TAGS
    concepts_dir = VAULT_ROOT / "zhishiku/wiki/concepts"
    if not concepts_dir.exists():
        return []

    matches = []
    for f in concepts_dir.glob("*.md"):
        fm = read_frontmatter(f)
        if not fm:
            continue
        tags = fm.get("tags", [])
        if not isinstance(tags, list):
            tags = [tags]
        tag_set = {str(t).strip().lstrip("#") for t in tags}
        # Match: any of the concept's tags are relevant
        scored = 0
        for t in tag_set:
            if f"#{t}" in relevant_tags:
                scored += 1
        if scored > 0:
            matches.append({
                "file": str(f.relative_to(VAULT_ROOT)).replace("\\", "/"),
                "title": str(fm.get("title", f.stem)),
                "tags": list(tag_set),
                "score": scored,
            })
    return matches


def main():
    parser = argparse.ArgumentParser(description="掉落掷骰器")
    parser.add_argument("--file", default=None, help="日报路径（默认今天）")
    parser.add_argument("--domain", default=None, help="强制指定领域（跳过自动检测）")
    parser.add_argument("--seed", type=int, default=None, help="随机种子（用于可复现验证）")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    # Find journal
    if args.file:
        jf = VAULT_ROOT / args.file
    else:
        today = date.today().isoformat()
        jf = JOURNAL_DIR / f"{today}.md"
    if not jf.exists():
        print(f"ERROR: Journal not found: {jf}", file=sys.stderr)
        sys.exit(1)

    domain = args.domain or extract_domain_from_journal(jf)
    if not domain:
        # Fallback: any domain
        domain = random.choice(list(DOMAIN_TAGS.keys()))

    # Roll
    tier, xp_mult, has_drop = roll_dice()

    result = {
        "date": jf.stem,
        "domain": domain,
        "tier": tier,
        "xp_multiplier": xp_mult,
        "has_knowledge_drop": has_drop,
        "drop": None,
    }

    # Knowledge drop
    if has_drop:
        matches = find_matching_concepts(domain)
        if not matches:
            # Fallback: all concepts
            concepts_dir = VAULT_ROOT / "zhishiku/wiki/concepts"
            if concepts_dir.exists():
                for f in concepts_dir.glob("*.md"):
                    fm = read_frontmatter(f)
                    if fm:
                        matches.append({
                            "file": str(f.relative_to(VAULT_ROOT)).replace("\\", "/"),
                            "title": str(fm.get("title", f.stem)),
                            "tags": [],
                            "score": 1,
                        })
        if matches:
            picked = random.choice(matches)
            clean_path = picked["file"]
            if clean_path.endswith(".md"):
                clean_path = clean_path[:-3]
            result["drop"] = {
                "title": picked["title"],
                "file": picked["file"],
                "wikilink": f"[[{clean_path}|{picked['title']}]]",
                "matched_tags": picked["tags"],
            }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        tier_emoji = {"normal": "⚪", "rare": "🟣", "epic": "🟡"}
        print(f"🎲 {tier_emoji.get(tier, '?')} {tier.upper()} — ×{xp_mult} XP")
        if has_drop and result["drop"]:
            print(f"🎒 获得：{result['drop']['wikilink']} — {domain}")
        elif has_drop:
            print("🎒 掉落触发，但无匹配概念")
        else:
            print("📦 无掉落")

    if args.dry_run:
        print("\n[dry-run] No changes written")


if __name__ == "__main__":
    main()
