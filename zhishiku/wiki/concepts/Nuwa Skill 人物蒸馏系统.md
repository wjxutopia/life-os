---
title: "Nuwa Skill — 女娲造人术"
type: concept
created: 2026-06-11
updated: 2026-06-11
sources:
  - wiki: "[[wiki/sources/Nuwa Skill]]"
    raw: "https://github.com/alchaincyf/nuwa-skill"
confidence: medium
summary: "六阶段人物 Skill 蒸馏系统——输入人名→6 路并行采集→三重验证提炼→构建可运行的认知操作系统。核心区分：提取 HOW they think，不是 WHAT they said"
tags:
  - Skill
  - 思维框架
  - 人物蒸馏
  - Agent
---

# Nuwa Skill — 女娲造人术

## 定义

一个自动将任何公众人物的思维方式蒸馏为可运行 Agent Skill 的系统。不复制言行，提取**认知操作系统**——心智模型（看世界的方式）、决策启发式（做判断的快速规则）、表达 DNA（语言特征）、反模式（绝对不会做的事）、诚实边界（做不到什么）。

## 核心流程图

```
输入名字/模糊需求
  ↓ Phase 0：需求澄清 + 诊断推荐
  ↓ Phase 1：6 路并行 Agent 采集（30+ 一手来源）
  ↓ Phase 2：三重验证提炼（15-30 候选 → 3-7 心智模型）
  ↓ Phase 3：按模板构建 SKILL.md（含自动推导的 Agentic Protocol）
  ↓ Phase 4：3 项质量测试（已知/边缘/风格，独立子 agent 执行）
  ↓ Phase 5：双 Agent 精炼（优化器 + 创建者双向视角）
  ↓
输出：可运行的 `[name]-perspective/SKILL.md`
```

## 六路并行采集（Phase 1）

这也是系统最有特色的一步——不是泛泛搜索，而是 6 个 Agent 各司其职，从不同维度覆盖一个人留下的所有公开痕迹。详见 [[wiki/sources/Nuwa Skill]] 中的采集维度表。

信息源优先级：用户提供的一手素材 > 本人著作 > 长对话/访谈 > 实际决策记录 > 社交媒体 > 他人评价 > 二手转述。黑名单：知乎、微信公众号、百度百科永久排除。

## 三重验证提炼（Phase 2）

Nuwa 的核心竞争力。一个观点要收录为心智模型，必须通过三个独立验证。详见 [[wiki/concepts/三重验证提炼法]]。

结果：15-30 个候选观点 → 3-7 个通过三重验证的心智模型 + 5-10 条决策启发式。

## 人物 Skill vs 主题 Skill

| 维度 | 人物 Skill | 主题 Skill |
|------|----------|----------|
| 核心 | 一个人的思维方式 | 一个领域的思维工具箱 |
| 心智模型来源 | 主要来自一个人 | 综合多人视角 |
| 表达风格 | 模拟此人的表达 | 中性但专业 |
| 矛盾处理 | 保留个人内在矛盾 | 呈现流派间分歧 |
| 验证方式 | 对比此人已知立场 | 对比领域内共识 |

## 诚实边界

每个生成的 Skill 必须明确写出局限：
- 蒸馏不了直觉——框架能提取，灵感不能
- 捕捉不了突变——截止到调研时间的快照
- 公开表达 ≠ 真实想法——只能基于公开信息
- **一个不告诉你局限在哪的 Skill，不值得信任**

## 与 Darwin Skill 的关系

"女娲造 Skill，达尔文让 Skill 进化。" Nuwa 的 Phase 5 双 Agent 精炼内置 Darwin 评估体系。两者是花叔 Skill 生态的上下游：Nuwa 创建 Skill → Darwin 持续优化 Skill。

详见 [[wiki/concepts/Darwin Skill 自主优化器]]。

## 与 zhishiku 的类比

Nuwa 与 zhishiku 做的事在结构上高度相似：
- Nuwa 的 6 路 Agent 采集 ≈ zhishiku 的并行子 agent ingest
- Nuwa 的三重验证 ≈ zhishiku 的魔鬼代言人 + confidence 判定
- Nuwa 的诚实边界 ≈ zhishiku source 页的魔鬼代言人质疑 section
- Nuwa 的"宁要诚实的 60 分，不要编造的 90 分" ≈ zhishiku 的"无法溯源强制 confidence: low"

但方向相反：Nuwa 产出线性的、可运行的 Skill 文件；zhishiku 产出网络状的、可链接的 wiki 页面。
