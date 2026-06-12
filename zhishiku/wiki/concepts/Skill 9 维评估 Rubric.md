---
title: "Skill 9 维评估 Rubric"
type: concept
created: 2026-06-11
updated: 2026-06-11
sources:
  - wiki: "[[wiki/sources/Darwin Skill]]"
    raw: "https://github.com/alchaincyf/darwin-skill"
confidence: medium
summary: "基于微软 SkillLens 论文实证的 Skill 质量评估框架——6 结构维度 + 1 效果维度（实测表现）+ 1 架构维度 + 1 meta-skill 维度，总分 100"
tags:
  - Skill
  - 评估
  - SkillLens
  - 质量标准
---

# Skill 9 维评估 Rubric

## 来源

基于微软 Research SkillLens 论文（arXiv 2605.23899）实证发现设计。论文核心发现：LLM-as-judge 评估 Skill 质量准确率仅 46.4%（接近随机），加入 meta-skill 三维度后提升到 73.8%。Darwin Skill v2.0 在此实证基础上设计了 9 维 rubric。

## 评分结构

### 结构维度（59 分）— 静态分析

| # | 维度 | 权重 | 核心要求 |
|---|------|------|---------|
| 1 | Frontmatter 质量 | 7 | name 规范、description 含"做什么+何时用+触发词"、禁结尾空话 |
| 2 | 工作流清晰度 | 12 | 步骤明确、有序号、每步有输入/输出 |
| 3 | 失败模式编码 | 12 | 必须显式编码 if-then fallback 路径，只写正向流程扣 ≥3 分 |
| 4 | 检查点设计 | 6 | 关键决策前 🔴/STOP/CHECKPOINT 显性标记 |
| 5 | 可执行具体性 | 17 | 禁止"建议/可以考虑/根据情况/灵活把握"——≥3 处扣 ≥3 分 |
| 6 | 资源整合度 | 4 | references/scripts/assets 引用正确 |

### 效果维度（35 分）— 需要实测

| # | 维度 | 权重 | 核心要求 |
|---|------|------|---------|
| 7 | 整体架构 | 12 | 结构清晰、不冗余不遗漏、AI 腔废话段落扣分 |
| 8 | 实测表现 | 23 | 跑 test-prompts，对比带/不带 skill 的输出质量（dim8 权重最高） |

### Meta-skill 维度（6 分）

| # | 维度 | 权重 | 核心要求 |
|---|------|------|---------|
| 9 | 反例与黑名单 | 6 | 必须有"不要做什么"的反例清单，只写"应该"没有"不要"扣 ≥3 分 |

## 关键设计决策

**权重最高的维度是实测表现（23 分）而非结构**。Skill 写得再漂亮，跑出来效果不好就是零。这与纯结构性 Skill 审查（只检查格式、步骤编号、路径可达）有本质区别。

**维度 3/5/9 来自 SkillLens 论文的实证**——这三个维度的加入使 LLM judge 准确率从 46.4% 提升到 73.8%：
- dim3（失败模式编码）：要求显式编码已知失败路径，不是简单"别犯错"式叮嘱
- dim5（可执行具体性）：禁止模糊措辞
- dim9（反例黑名单）：必须有"不要做什么"的否定性约束

**维度相关簇（dim2/3/4）**：工作流清晰度、失败模式编码、检查点设计是相关簇——修一个时另两个常跟着涨。

## 评分机制

- 维度 1-7、9：主 agent 静态分析打分（1-10）
- 维度 8：子 agent 独立跑 2-3 个 test-prompts，对比带/不带 skill 的输出质量
- 总分 = Σ(维度分 × 权重) / 10，满分 100
- 改进后总分必须严格高于改进前才保留
- 棘轮规则：连续 2 轮 Δ < 2 分 → break（见好就收）

## 局限性

- Rubric 能识别 gross degradation（严重退化），但 fine-grained quality difference（细微质量差异）仍不可信——重要决策必须人审
- dry_run 比例 > 30% 时维度 8 形同虚设
- 独立评委的"独立性"基于不同 Claude session，但底层模型相同——共享底层偏见

## 关联

- [[wiki/concepts/Darwin Skill 自主优化器]] — 使用本 rubric 的优化系统
- [[wiki/sources/Darwin Skill]] — 源文件，含完整的 SkillLens 论文证据和 controlled study 数据
- [[wiki/concepts/脚本-Skill-Agent三层金字塔]] — 维度 5（可执行具体性）与"脚本层"的确定性要求同源
