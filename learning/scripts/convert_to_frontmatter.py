#!/usr/bin/env python3
"""批量将概念文件正文状态块转换为 YAML frontmatter"""
import re
import os
from pathlib import Path

LEARNING_DIR = Path(os.environ["HOME"]) / ".claude" / "learning"

# 状态映射
STATUS_MAP = {
    "🆕待学习": ("new", 0),
    "🔥掌握中": ("mastering", 1),
    "✅已掌握": ("mastered", 3),
    "🔄待复习": ("review", 1),
}

# 可信度映射
CRED_MAP = {
    "🟢": "green",
    "🟡": "yellow",
    "🟠": "orange",
    "🔴": "red",
}

# 每个概念的 tag 分类（基于 roadmap.md 分析）
CONCEPT_TAGS = {
    # 阶段一：叙事原子与开篇部署
    "01_场景与价值转换": ["叙事基础", "通用技法"],
    "02_冲突设计": ["叙事基础", "通用技法"],
    "03_期待管理": ["叙事基础", "通用技法"],
    "04_对白写作基础": ["叙事基础", "通用技法"],
    "05_翻页欲": ["章间咬合", "网文专属"],
    "06_循环升级弧": ["叙事骨架", "网文专属"],
    "07_黄金三章": ["开篇部署", "网文专属"],
    "08_世界观设计": ["世界观", "通用技法"],
    # 阶段二：人物与世界观
    "09_角色原型与欲望设计": ["人物设计", "通用技法"],
    "10_网文主角六要素": ["人物设计", "网文专属"],
    "11_仇恨设计与反派层级": ["人物设计", "网文专属"],
    "12_配角系统": ["人物设计", "网文专属"],
    "13_世界观漏斗法": ["世界观", "网文专属"],
    "14_Show Don't Tell与视角控制": ["叙事技法", "通用技法"],
    # 阶段三：爽点与章节工程
    "15_爽点类型全谱": ["爽点设计", "网文专属"],
    "16_五步法单章结构": ["章节工程", "网文专属"],
    "17_密度排布与疲劳管理": ["章节工程", "网文专属"],
    "18_付费点设计与情绪拉扯": ["章节工程", "网文专属"],
    "19_拆书方法": ["学习方法", "通用技法"],
    "20_短篇练手": ["实战训练", "通用技法"],
    # 阶段四：长篇连载操作实务
    "21_主线升级链": ["长篇结构", "网文专属"],
    "22_换地图策略": ["长篇结构", "网文专属"],
    "23_内容模块设计": ["章节工程", "网文专属"],
    "24_日更节奏与存稿策略": ["连载管理", "网文专属"],
    "25_卡文诊断与修复": ["连载管理", "网文专属"],
    "26_追订维护": ["连载管理", "网文专属"],
    # 阶段五：持续产出与平台
    "27_大纲动态维护": ["连载管理", "网文专属"],
    "28_改稿方法": ["生产流程", "通用技法"],
    "29_断更恢复": ["连载管理", "网文专属"],
    "30_平台选择与投稿": ["平台运营", "网文专属"],
}

def convert_file(filepath: Path):
    content = filepath.read_text(encoding="utf-8")

    # 提取标题（H1 标题，去掉可能的编号前缀如 "01_"/"1. "）
    title_match = re.match(r'^# (.+)$', content, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else filepath.stem

    # 提取字段
    status_match = re.search(r'\*\*状态\*\*[：:]\s*(.+?)(?:\s*\n|$)', content)
    assoc_match = re.search(r'\*\*关联\*\*[：:]\s*(.+?)(?:\s*\n|$)', content)
    cred_match = re.search(r'\*\*可信度\*\*[：:]\s*(.+?)(?:\s*\n|$)', content)
    created_match = re.search(r'\*\*创建\*\*[：:]\s*(\S+)', content)
    review_match = re.search(r'\*\*复习\*\*[：:]\s*(.+?)(?:\s*\n|$)', content)

    # 映射状态
    status_raw = status_match.group(1).strip() if status_match else "🆕待学习"
    status, mastery = STATUS_MAP.get(status_raw, ("new", 0))

    # 映射可信度
    cred_raw = cred_match.group(1).strip() if cred_match else "🟡搜索验证"
    cred_value = "yellow"
    for emoji, value in CRED_MAP.items():
        if emoji in cred_raw:
            cred_value = value
            break

    # 关联列表（原始文本可能含 [[xxx]] 或纯文本）
    connections = []
    if assoc_match:
        raw = assoc_match.group(1).strip()
        # 先把 [[xxx]] 格式剥掉外层，统一处理
        raw = re.sub(r'\[\[(.+?)\]\]', r'\1', raw)
        connections = [c.strip() for c in raw.replace("、", ",").split(",") if c.strip()]

    # 日期
    created = created_match.group(1).strip() if created_match else ""
    last_review_raw = review_match.group(1).strip() if review_match else "-"
    last_review = last_review_raw if last_review_raw not in ("-", "") else ""

    # 文件名标识
    file_key = filepath.stem

    # 获取标签
    tags = CONCEPT_TAGS.get(file_key, [])

    # 确定阶段
    num = int(file_key.split("_")[0]) if file_key[0].isdigit() else 0
    if 1 <= num <= 8:
        phase = 1
    elif 9 <= num <= 14:
        phase = 2
    elif 15 <= num <= 20:
        phase = 3
    elif 21 <= num <= 26:
        phase = 4
    elif 27 <= num <= 30:
        phase = 5
    else:
        phase = 0

    # 构建 frontmatter
    frontmatter_lines = ["---"]
    frontmatter_lines.append(f'title: "{title}"')
    frontmatter_lines.append(f"status: {status}")
    frontmatter_lines.append(f"mastery: {mastery}")
    frontmatter_lines.append(f"domain: 网文创作")
    frontmatter_lines.append(f"phase: {phase}")
    frontmatter_lines.append(f"credibility: {cred_value}")
    frontmatter_lines.append(f"created: {created}")
    if last_review:
        frontmatter_lines.append(f"last_review: {last_review}")
    frontmatter_lines.append("tags:")
    for t in tags:
        frontmatter_lines.append(f"  - {t}")
    if connections:
        frontmatter_lines.append("connections:")
        for c in connections:
            frontmatter_lines.append(f'  - "[[{c}]]"')
    frontmatter_lines.append("---")

    frontmatter_block = "\n".join(frontmatter_lines) + "\n"

    # 移除旧正文状态块（**状态**、**关联**、**可信度**、**创建**、**复习** 行及后面的空行）
    body = content
    # 找到标题行之后，第一个 --- 之前的所有 **xxx** 行
    # 策略：匹配从 "**状态**" 开始到 "**复习**" 结束的整个块
    body = re.sub(r'\*\*状态\*\*[：:].+?\n', '', body)
    body = re.sub(r'\*\*关联\*\*[：:].+?\n', '', body)
    body = re.sub(r'\*\*可信度\*\*[：:].+?\n', '', body)
    body = re.sub(r'\*\*创建\*\*[：:].+?\n', '', body)
    body = re.sub(r'\*\*复习\*\*[：:].+?\n', '', body)
    # 移除标题后的空行中的多余空行
    body = re.sub(r'^# (.+)\n\n\n+', r'# \1\n\n', body)

    # 如果文件已有 frontmatter（以 --- 开头的内容），替换它
    if body.startswith("---"):
        # 找到第二个 ---
        second_dash = body.find("---", 3)
        if second_dash > 0:
            body = body[second_dash + 3:].lstrip()

    new_content = frontmatter_block + "\n" + body.lstrip()

    # 清理多余空行
    new_content = re.sub(r'\n{4,}', '\n\n\n', new_content)

    return new_content


def main():
    concepts_dir = LEARNING_DIR / "网文创作" / "concepts"
    if not concepts_dir.exists():
        print(f"目录不存在: {concepts_dir}")
        return

    for f in sorted(concepts_dir.glob("*.md")):
        old = f.read_text(encoding="utf-8")
        new = convert_file(f)
        if old != new:
            f.write_text(new, encoding="utf-8")
            print(f"  ✓ {f.name}")
        else:
            print(f"  - {f.name} (无变化)")

    print("完成")

if __name__ == "__main__":
    main()
