---
title: "Boris Cherny"
type: entity
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-DeepSeek]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告DeepSeek.md]]"
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-Kimi]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告kimi.md]]"
confidence: medium
summary: "Anthropic Claude Code 负责人，前 Meta Principal Engineer (IC8)，O'Reilly《Programming TypeScript》作者，Loop Engineering 的关键产业验证者"
tags:
  - 人物
  - AI工程化
  - Anthropic
---

# Boris Cherny

**角色**：Anthropic Claude Code 负责人
**前职**：Meta Principal Engineer（IC8，Meta 内部最高级别个人贡献者）
**著作**：O'Reilly《Programming TypeScript》
**关联概念**：[[wiki/concepts/Loop Engineering]]

## 核心贡献

### Claude Code 的 Loop 化（2026 年）

Cherny 在 Anthropic 内部推动了一项关键转变：让工程师不再把 Claude Code 当"对话工具"用，而是当做可以定时唤醒、自主发现任务、自动执行和验证的"自动化系统"。

他在团队内部推行的循环系统使工程师的日常代码产出提升 8 倍，超过 80% 合并到生产环境的代码由 Claude 独立编写。

### 标志性声明（2026 年 5 月底）

Cherny 在 X 上发表了一条后来被反复引用的推文：

> "I don't prompt Claude anymore. I have loops running that prompt Claude and figuring out what to do. My job is to write loops."

"我不再给 Claude 写提示词了。我有循环在运行，它们会提示 Claude、判断下一步做什么。我的工作是写循环。"

这条声明与 Peter Steinberger 几乎同时发出的类似声明（相隔不到 72 小时）被广泛视为 Loop Engineering 范式确立的标志性事件。

### Anthropic 产品化推动

2026 年 3 月，Claude Code 发布 hooks 和 `/loop` 命令——标志着 Loop 模式从社区实践正式进入商业产品。2026 年 6 月，Anthropic 将 Claude Cowork 速率限制翻倍，为 Loop Engineering 提供更大 token 预算。

## 历史地位

Cherny 为 Loop Engineering 提供了关键的"大工业验证"：他不是草根黑客也不是理论家，而是在顶级 AI 公司内部将 Loop Engineering 推行到生产环境的人。他的技术背景（Meta IC8 + 传统软件工程深度经验）给了他的主张以超越业余实验的权重。

---

> ⚠️ **confidence 升至 medium**：双源（DeepSeek + Kimi 报告）对 Cherny 的核心角色和 Timeline 描述一致。但"8 倍产出"和"100% 自写代码库"仍为 Anthropic 内部自报，无独立审计。Cherny 的 X 账号、公开演讲和 Anthropic 官方发布应作为一级溯源目标。

---

## 新证据：Kimi 横纵分析补充

> ⚠️ **新证据** — 2026-06-10 来自 [[wiki/sources/Loop Engineering 横纵分析-Kimi]]

### 时间线细化

Kimi 报告将 Cherny 的转变描述为更具体的两阶段：
1. **2025 年 11 月**：删除 IDE，完全让 Claude Code 接管所有编码工作
2. **2026 年 3 月**：宣布 Claude Code 代码库已 100% 由 Claude Code 自身编写

### 叙事差异

Kimi 报告将 Cherny 的转变定性为"顿悟式"而非渐进式，强调他说的"I don't prompt Claude anymore"作为一种方法论的断裂。这与 DeepSeek 报告中对 Cherny "大工业验证"的定位互补——前者强调断裂性，后者强调规模验证。

### 质疑标记

> ⚠️ **Kimi 源摘要页的质疑 2** 特指 Cherny 的 100% 自写声明：作为 Anthropic 的 Claude Code 负责人，Cherny 有极端动机推广自家产品。这一声明没有任何独立验证或第三方复现。它应当被视为营销叙事而非可复现的实验结果。参见 [[wiki/sources/Loop Engineering 横纵分析-Kimi]] 魔鬼代言人部分。
