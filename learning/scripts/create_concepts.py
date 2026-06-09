#!/usr/bin/env python3
"""批量创建/更新概念文件：生成 frontmatter + 空白正文模板"""
import os
import sys
from pathlib import Path
from datetime import date

# Fix Windows encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

VAULT = Path(r"C:\Users\Administrator\.claude\learning")
TODAY = str(date.today())

TEMPLATE_BODY = """
## 我的理解
[费曼检验后填写]

## 核心要点
[学习后填写]

## 常见误解
[费曼检验中暴露的错误，记录于此]
"""

def make_frontmatter(title, status, mastery, domain, phase, credibility, tags, connections, created, last_review=""):
    lines = ["---"]
    lines.append(f'title: "{title}"')
    lines.append(f"status: {status}")
    lines.append(f"mastery: {mastery}")
    lines.append(f"domain: {domain}")
    lines.append(f"phase: {phase}")
    lines.append(f"credibility: {credibility}")
    lines.append(f"created: {created}")
    if last_review:
        lines.append(f"last_review: {last_review}")
    if tags:
        lines.append("tags:")
        for t in tags:
            lines.append(f"  - {t}")
    if connections:
        lines.append("connections:")
        for c in connections:
            lines.append(f'  - "[[{c}]]"')
    lines.append("---")
    return "\n".join(lines)

def write_concept(filepath, title, status="new", mastery=0, domain="", phase=1,
                  credibility="yellow", tags=None, connections=None, created=TODAY, last_review=""):
    fm = make_frontmatter(title, status, mastery, domain, phase, credibility, tags or [], connections or [], created, last_review)
    content = f"{fm}\n\n# {title}\n{TEMPLATE_BODY}"
    filepath.parent.mkdir(parents=True, exist_ok=True)
    filepath.write_text(content, encoding="utf-8")
    print(f"  [OK] {filepath.name}")

def update_tags(filepath, new_tags):
    """更新已有概念文件的 tags，保留其他 frontmatter 不变"""
    text = filepath.read_text(encoding="utf-8")
    lines = text.split("\n")

    # 找到 tags 段的范围
    in_tags = False
    tag_start = -1
    tag_end = -1
    for i, line in enumerate(lines):
        if line.strip() == "tags:" and not in_tags:
            in_tags = True
            tag_start = i
            continue
        if in_tags:
            if line.startswith("  - "):
                tag_end = i
            else:
                break

    if tag_start == -1:
        print(f"  [WARN] {filepath.name}: 未找到 tags 字段，跳过")
        return

    # 替换 tags 段
    new_tag_lines = ["tags:"] + [f"  - {t}" for t in new_tags]
    new_lines = lines[:tag_start] + new_tag_lines + lines[tag_end + 1:]
    filepath.write_text("\n".join(new_lines), encoding="utf-8")
    print(f"  [OK] {filepath.name} tags -> {new_tags}")


# ============================================================
# 1. 更新网文创作 tags
# ============================================================
print("=== 1. 更新网文创作 tags ===")

WEBWRITING_TAGS = {
    # Phase 1
    "01_场景与价值转换": ["叙事基础"],
    "02_冲突设计": ["叙事基础"],
    "03_期待管理": ["叙事基础"],
    "04_对白写作基础": ["叙事技法"],
    "05_翻页欲": ["章节工程"],
    "06_循环升级弧": ["故事结构"],
    "07_黄金三章": ["故事结构", "开篇部署"],
    "08_世界观设计": ["世界观"],
    # Phase 2
    "09_角色原型与欲望设计": ["人物设计"],
    "10_网文主角六要素": ["人物设计"],
    "11_仇恨设计与反派层级": ["人物设计"],
    "12_配角系统": ["人物设计"],
    "13_世界观漏斗法": ["世界观"],
    "14_Show Don't Tell与视角控制": ["叙事技法"],
    # Phase 3
    "15_爽点类型全谱": ["爽点设计"],
    "16_五步法单章结构": ["章节工程"],
    "17_密度排布与疲劳管理": ["章节工程"],
    "18_付费点设计与情绪拉扯": ["章节工程"],
    "19_拆书方法": ["学习方法", "叙事技法"],
    "20_短篇练手": ["实战训练"],
    # Phase 4
    "21_主线升级链": ["故事结构", "长篇管理"],
    "22_换地图策略": ["长篇管理"],
    "23_内容模块设计": ["章节工程"],
    "24_日更节奏与存稿策略": ["长篇管理"],
    "25_卡文诊断与修复": ["长篇管理"],
    "26_追订维护": ["长篇管理"],
    # Phase 5
    "27_大纲动态维护": ["长篇管理"],
    "28_改稿方法": ["生产流程"],
    "29_断更恢复": ["长篇管理"],
    "30_平台选择与投稿": ["平台运营"],
}

concepts_dir = VAULT / "网文创作" / "concepts"
for fname, tags in WEBWRITING_TAGS.items():
    fpath = concepts_dir / f"{fname}.md"
    if fpath.exists():
        update_tags(fpath, tags)
    else:
        print(f"  [WARN] {fname} 不存在，跳过")


# ============================================================
# 2. 创建 AI工程师 36 个概念文件
# ============================================================
print("\n=== 2. 创建 AI工程师 概念 ===")

AI_CONCEPTS = [
    # (文件名, title, phase, tags, connections)
    # Phase 1: AI全景定位
    ("01_AI全景定位", "AI->ML->DL->LLM：这几个词到底什么关系", 1,
     ["AI原理"], ["三种学习范式", "为什么AI爆发"]),
    ("02_三种学习范式", "三种学习范式：监督学习、无监督学习、强化学习", 1,
     ["AI原理"], ["AI全景定位", "为什么AI爆发"]),
    ("03_为什么AI爆发", "为什么 AI 在过去几年突然爆发", 1,
     ["AI原理"], ["AI全景定位", "自回归生成"]),

    # Phase 2: 神经网络核心直觉
    ("04_神经网络直觉", "神经网络的直觉：不是人类大脑，是函数拟合器", 2,
     ["AI原理"], ["参数是什么", "训练即调参数"]),
    ("05_参数是什么", "参数是什么：70B参数意味着什么", 2,
     ["AI原理"], ["神经网络直觉", "训练即调参数"]),
    ("06_训练即调参数", "训练就是调参数：梯度下降的直观理解", 2,
     ["AI原理"], ["参数是什么", "损失函数", "训练流水线"]),
    ("07_损失函数", "损失函数：模型怎么知道自己错了", 2,
     ["AI原理"], ["训练即调参数", "训练流水线"]),

    # Phase 3: Transformer与LLM
    ("08_Token与嵌入空间", "Token 与嵌入空间", 3,
     ["AI原理"], ["分词算法BPE", "Embedding与向量检索"]),
    ("09_分词算法BPE", "分词算法 BPE：Token 怎么来的", 3,
     ["AI原理"], ["Token与嵌入空间"]),
    ("10_注意力机制", "注意力机制——Q/K/V 三角色", 3,
     ["AI原理"], ["上下文窗口", "自回归生成", "温度与幻觉"]),
    ("11_上下文窗口", "上下文窗口：为什么有长度限制", 3,
     ["AI原理"], ["注意力机制"]),
    ("12_自回归生成", "自回归生成：一个字一个字往外蹦的原理", 3,
     ["AI原理"], ["注意力机制", "Prompt工程"]),

    # Phase 4: 使用技能
    ("13_Embedding与向量检索", "Embedding 与向量检索：语义搜索的原理", 4,
     ["提示工程"], ["Token与嵌入空间", "RAG"]),
    ("14_Prompt工程", "Prompt 工程：怎么把任务表达对", 4,
     ["提示工程"], ["自回归生成", "Function calling"]),
    ("15_Context工程", "Context 工程：给模型看什么", 4,
     ["提示工程"], ["Prompt工程"]),
    ("16_RAG", "RAG（检索增强生成）：给 LLM 装上外脑", 4,
     ["提示工程"], ["Embedding与向量检索", "Prompt工程"]),
    ("17_Agent安全", "评估 AI 输出与 Agent 安全", 4,
     ["Agent工程"], ["自回归生成", "温度与幻觉", "Agent基础循环"]),
    ("18_Function calling", "Function calling：让 AI 调用外部工具", 4,
     ["Agent工程"], ["Agent基础循环"]),
    ("19_MCP协议", "MCP 与 Agent 协议：四层协议体系", 4,
     ["Agent工程"], ["多Agent协作"]),

    # Phase 5: 训练、推理与模型行为
    ("20_训练流水线", "训练流水线：预训练->SFT->RLHF", 5,
     ["模型训练"], ["训练即调参数", "损失函数"]),
    ("21_推理机制", "推理时模型在做什么：forward pass 与 decoding", 5,
     ["模型训练"], ["注意力机制"]),
    ("22_温度与幻觉", "温度、采样与幻觉：为什么同样问题不同回答", 5,
     ["模型训练"], ["注意力机制"]),
    ("23_模型经济", "模型选择框架与模型经济", 5,
     ["模型训练"], []),
    ("24_MoE混合专家", "MoE（混合专家）：GPT-4 为什么有两个参数数", 5,
     ["AI原理"], []),

    # Phase 6: 前沿架构与应用
    ("25_图像生成", "图像生成原理：Stable Diffusion 直觉", 6,
     ["多模态"], []),
    ("26_视频生成", "视频理解与生成：视频 = 图像序列 + 时间维度", 6,
     ["多模态"], []),
    ("27_Agent基础循环", "AI Agent 基础循环：Agent = Model + Scaffolding + Harness", 6,
     ["Agent工程"], ["Function calling", "Harness工程"]),
    ("28_Harness工程", "Harness Engineering（驾驭工程）", 6,
     ["Agent工程"], ["Agent基础循环", "AI编程Agent生态"]),
    ("29_AI编程Agent生态", "AI 编程 Agent 架构模式与生态", 6,
     ["Agent工程"], ["Harness工程", "多Agent协作"]),
    ("30_多Agent协作", "多 Agent 协作：五种架构模式", 6,
     ["Agent工程"], ["MCP协议", "AI编程Agent生态", "Agent记忆"]),
    ("31_Agent记忆", "Agent 记忆与上下文", 6,
     ["Agent工程"], ["多Agent协作"]),
    ("32_推理模型", "推理模型：模型内部的慢思考", 6,
     ["模型训练"], []),
    ("33_多模态与GUI-Agent", "原生多模态 + GUI Agent", 6,
     ["多模态", "Agent工程"], []),
    ("34_Agent-Skills", "Agent Skills 编写与管理", 6,
     ["Agent工程"], ["Harness工程"]),
    ("35_Agent经济性与护栏", "Agent 生产经济性与护栏", 6,
     ["Agent工程"], ["Agent基础循环"]),
    ("36_AI-Native组织", "AI-Native 工程组织与流程", 6,
     ["Agent工程"], []),
]

ai_dir = VAULT / "AI工程师" / "concepts"
for fname, title, phase, tags, connections in AI_CONCEPTS:
    write_concept(ai_dir / f"{fname}.md", title, domain="AI工程师",
                  phase=phase, tags=tags, connections=connections)


# ============================================================
# 3. 创建导演基础 23 个概念文件
# ============================================================
print("\n=== 3. 创建导演基础 概念 ===")

DIRECTOR_CONCEPTS = [
    # Phase 1: 视觉基本语法
    ("01_镜头尺寸", "镜头尺寸（景别）", 1, ["影像语法"], ["透镜与焦距"]),
    ("02_透镜与焦距", "透镜与焦距", 1, ["影像语法"], ["镜头尺寸", "基本构图原则"]),
    ("03_基本构图原则", "基本构图原则", 1, ["影像语法"], ["透镜与焦距", "从镜头到画格"]),
    ("04_从镜头到画格", "从镜头到画格：连续与并置", 1, ["影像语法"], ["基本构图原则"]),

    # Phase 2: 视觉设计
    ("05_空间深度", "空间深度：透视、景深、层次", 2, ["视觉设计"], ["二维平面空间"]),
    ("06_二维平面空间", "二维平面空间", 2, ["视觉设计"], ["空间深度", "光线与照明"]),
    ("07_光线与照明", "光线与照明基础", 2, ["视觉设计"], ["二维平面空间"]),
    ("08_线条与形状", "线条与形状的视觉力量", 2, ["视觉设计"], []),
    ("09_色调", "色调：明暗与氛围", 2, ["视觉设计"], []),
    ("10_色彩", "色彩：情感与符号", 2, ["视觉设计"], []),
    ("11_开闭式构图", "开放与封闭式构图", 2, ["视觉设计"], []),
    ("12_对比与亲和", "对比与亲和：视觉结构的核心原则", 2, ["视觉设计"], ["空间深度"]),

    # Phase 3: 调度与连续性
    ("13_180度规则", "180度规则与30度规则", 3, ["连续性规则"], ["屏幕方向"]),
    ("14_屏幕方向", "屏幕方向与连续性", 3, ["连续性规则"], ["180度规则", "视线匹配"]),
    ("15_视线匹配", "视线与视线匹配", 3, ["连续性规则"], ["屏幕方向"]),
    ("16_双人调度", "双人对话：调度与机位选择", 3, ["场面调度"], ["三人调度"]),
    ("17_三人调度", "三人及以上场景：调度与机位", 3, ["场面调度"], ["双人调度"]),
    ("18_表演基础", "表演基础：角色的表情、身体语言与走位的心理动机", 3,
     ["表演指导", "人物设计"], ["走位法则"]),
    ("19_走位法则", "演员走位法则", 3, ["场面调度"], ["表演基础"]),

    # Phase 4: 运动、表演与声音
    ("20_摄影机运动", "摄影机运动：推拉摇移跟", 4, ["镜头运动"], ["场景覆盖"]),
    ("21_场景覆盖", "场景覆盖策略：主镜头到全覆盖", 4, ["镜头运动"], ["摄影机运动"]),
    ("22_运动编排", "运动镜头的编排", 4, ["镜头运动"], ["场景覆盖"]),
    ("23_声音与视听", "声音：视听关系与声画对位", 4, ["声音设计"], []),
]

director_dir = VAULT / "导演基础" / "concepts"
for fname, title, phase, tags, connections in DIRECTOR_CONCEPTS:
    write_concept(director_dir / f"{fname}.md", title, domain="导演基础",
                  phase=phase, tags=tags, connections=connections)


# ============================================================
# 4. 创建分镜技法 18 个概念文件
# ============================================================
print("\n=== 4. 创建分镜技法 概念 ===")

STORYBOARD_CONCEPTS = [
    # Phase 1: 分镜标记基础
    ("01_脚本分解", "故事节拍与脚本分解", 1, ["分镜语言"], ["板面规范"]),
    ("02_板面规范", "故事板功能与板面规范", 1, ["分镜语言"], ["脚本分解", "景别标记"]),
    ("03_景别标记", "景别标记体系", 1, ["分镜语言"], ["板面规范", "角度标记"]),
    ("04_角度标记", "镜头角度标记体系", 1, ["分镜语言"], ["景别标记"]),

    # Phase 2: 镜头描述标记
    ("05_运镜标记", "运镜标记", 2, ["分镜语言"], ["转场标记"]),
    ("06_转场标记", "转场类型的标记", 2, ["分镜语言"], ["运镜标记", "连续性标记"]),
    ("07_连续性标记", "180度法则与连续性标记", 2, ["分镜语言"], ["转场标记", "屏幕地理标记"]),
    ("08_屏幕地理标记", "屏幕地理与视线匹配标记", 2, ["分镜语言"], ["连续性标记"]),

    # Phase 3: 视觉叙事技法
    ("09_视觉引导", "视觉引导与构图应用", 3, ["分镜语言", "叙事技法"], ["光影氛围"]),
    ("10_光影氛围", "光影与氛围的表达", 3, ["分镜语言"], ["视觉引导"]),
    ("11_透镜标注", "透镜标注与画框运用", 3, ["分镜语言"], []),
    ("12_视觉母题", "视觉母题速查", 3, ["分镜语言"], []),

    # Phase 4: AI漫剧分镜专项
    ("13_提示词格式", "提示词输出格式", 4, ["AI工具链", "分镜语言"], ["角色锚点"]),
    ("14_角色锚点", "跨镜头一致性（上）：角色外貌锚点与场景描述模板", 4,
     ["AI工具链"], ["提示词格式", "seed控制"]),
    ("15_seed控制", "跨镜头一致性（下）：seed 固定与变体控制、运动连续性", 4,
     ["AI工具链"], ["角色锚点"]),
    ("16_AI视频工具", "AI 视频工具生态", 4, ["AI工具链"], []),
    ("17_漫剧独有元素", "漫剧独有分镜元素", 4, ["分镜语言"], []),

    # Phase 5: 综合项目
    ("18_综合项目", "综合项目：剧本->分镜脚本->AI提示词完整产出", 5,
     ["实战训练"], ["提示词格式", "角色锚点", "seed控制"]),
]

sb_dir = VAULT / "分镜技法" / "concepts"
for fname, title, phase, tags, connections in STORYBOARD_CONCEPTS:
    write_concept(sb_dir / f"{fname}.md", title, domain="分镜技法",
                  phase=phase, tags=tags, connections=connections)


# ============================================================
# 5. 创建两性社交 25 个概念文件
# ============================================================
print("\n=== 5. 创建两性社交 概念 ===")

SOCIAL_CONCEPTS = [
    # Phase 1: 心态地基
    ("01_稀缺与丰盈", "稀缺心态与丰盈心态", 1, ["心态建设"], ["自我价值脱钩"]),
    ("02_自我价值脱钩", "自我价值与外部验证脱钩", 1, ["心态建设"], ["稀缺与丰盈", "真实vs讨好"]),
    ("03_真实vs讨好", "真实表达 vs 讨好型人格", 1, ["心态建设", "沟通技法"], ["自我价值脱钩", "结果独立"]),
    ("04_结果独立", "结果独立与关系投资平衡", 1, ["心态建设"], ["真实vs讨好"]),
    ("05_依恋风格", "成人依恋风格", 1, ["心态建设", "心理认知"], []),
    ("06_社交焦虑", "社交焦虑与渐进暴露", 1, ["心态建设"], ["依恋风格"]),

    # Phase 2: 社交沟通基础
    ("07_线上聊天", "线上聊天的节奏与邀约过渡", 2, ["沟通技法"], ["倾听追问"]),
    ("08_倾听追问", "积极倾听与追问技巧", 2, ["沟通技法"], ["线上聊天", "话题延伸"]),
    ("09_话题延伸", "话题延伸与对话线程", 2, ["沟通技法"], ["倾听追问", "冷读术"]),
    ("10_冷读术", "冷读术：观察->推断->验证", 2, ["沟通技法"], ["话题延伸"]),
    ("11_自嘲式幽默", "自嘲式幽默", 2, ["沟通技法"], []),

    # Phase 3: 女性心理与社交信号
    ("12_择偶心理学", "女性择偶心理学", 3, ["心理认知"], ["接近信号"]),
    ("13_接近信号", "接近信号与回避信号", 3, ["心理认知"], ["择偶心理学", "社交证明"]),
    ("14_社交证明", "社交证明与预选", 3, ["心理认知"], ["接近信号"]),
    ("15_社交主导力", "社交主导力与情绪边界", 3, ["心理认知", "沟通技法"], []),
    ("16_边界与同意", "尊重边界与同意", 3, ["心理认知"], ["边界设立"]),

    # Phase 4: 关系推进
    ("17_吸引螺旋", "吸引螺旋", 4, ["关系推进"], ["约会设计"]),
    ("18_约会设计", "约会设计与场地选择", 4, ["关系推进"], ["吸引螺旋", "身体语言"]),
    ("19_身体语言", "身体语言与接触升级", 4, ["关系推进"], ["约会设计"]),
    ("20_调侃式幽默", "调侃式幽默（teasing）", 4, ["关系推进", "沟通技法"], []),
    ("21_确认关系", "确认关系：时机与方式", 4, ["关系推进"], ["吸引螺旋"]),

    # Phase 5: 防御与长期维护
    ("22_PUA识别", "PUA 操纵技术拆解", 5, ["防御识别"], ["情感操纵识别"]),
    ("23_情感操纵识别", "情感操纵识别", 5, ["防御识别"], ["PUA识别", "边界设立"]),
    ("24_边界设立", "边界设立", 5, ["防御识别"], ["情感操纵识别", "长期关系"]),
    ("25_长期关系", "长期关系维护", 5, ["关系推进", "防御识别"], ["边界设立"]),
]

social_dir = VAULT / "两性社交" / "concepts"
for fname, title, phase, tags, connections in SOCIAL_CONCEPTS:
    write_concept(social_dir / f"{fname}.md", title, domain="两性社交",
                  phase=phase, tags=tags, connections=connections)


print("\n=== 全部完成 ===")
print(f"  更新: 网文创作 tags")
print(f"  新建: AI工程师 {len(AI_CONCEPTS)} + 导演基础 {len(DIRECTOR_CONCEPTS)} + 分镜技法 {len(STORYBOARD_CONCEPTS)} + 两性社交 {len(SOCIAL_CONCEPTS)} = {len(AI_CONCEPTS) + len(DIRECTOR_CONCEPTS) + len(STORYBOARD_CONCEPTS) + len(SOCIAL_CONCEPTS)} 个概念文件")
