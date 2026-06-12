---
title: "Darwin Skill 自主优化器"
type: concept
created: 2026-06-11
updated: 2026-06-11
sources:
  - wiki: "[[wiki/sources/Darwin Skill]]"
    raw: "https://github.com/alchaincyf/darwin-skill"
confidence: medium
summary: "受 Karpathy autoresearch 启发的自主 Skill 优化系统——9 维评估 rubric + git 棘轮机制 + 独立子 agent 评分 + 人在回路三层守关"
tags:
  - Skill
  - 自主优化
  - 评估
  - Agent
---

# Darwin Skill 自主优化器

## 定义

一个让 Agent Skill 自我进化的系统。核心理念：**评估 → 改进 → 实测验证 → 人类确认 → 保留或回滚**。继承自 Karpathy autoresearch 的"只保留可测量的改进"哲学，从模型训练搬到了 Skill 优化。

## 五条核心原则

| # | 原则 | 说明 |
|---|------|------|
| 1 | 单一可编辑资产 | 每次只改一个 SKILL.md，变量可控，改进可归因 |
| 2 | 双重评估 | 结构评分（静态分析）+ 效果验证（跑 test-prompts） |
| 3 | 棘轮机制 | 只保留改进，自动回滚退步，分数只升不降 |
| 4 | 独立评分 | 评分用子 agent（2 个独立 judge），避免"自己改自己评"（SkillLens 实证 LLM 自评准确率仅 46.4%） |
| 5 | 人在回路 | 每个 Skill 优化完后 🔴 CHECKPOINT 强制暂停等用户确认 |

## 优化循环

```
Phase 0（初始化）→ Phase 0.5（设计 test-prompts）→ Phase 1（基线评估）
→ 🔴 CHECKPOINT → Phase 2（诊断→改进→评估→决策，MAX_ROUNDS=3）
→ 每 skill 后 🔴 CHECKPOINT → Phase 2.5（探索性重写，按需）
→ Phase 3（汇总报告 + 成果卡片）
```

**Phase 2 核心逻辑**：
1. 找最低维度 → 生成 1 个改进方案 → 编辑 SKILL.md → git commit
2. 启动 2 个独立子 agent 重新评分
3. 新分 > 旧分 → 保留；否则 → git revert
4. 单轮 Δ < 1 分 → 早停；连续 2 轮 Δ < 2 分 → break

## 评估体系

详见 [[wiki/concepts/Skill 9 维评估 Rubric]]。

关键特征：
- 不仅看结构（格式、步骤），更看效果（跑 test-prompts 对比带/不带 skill 的输出）
- 维度 8（实测表现）权重最高（23/100）
- 新增三个 SkillLens 维度：失败模式编码、可执行具体性、反例黑名单

## 8 条反例黑名单

每条来自真实踩坑（详见 [[wiki/sources/Darwin Skill]]）：

1. 同 context 自评自改
2. `git reset --hard` 当回滚
3. 为凑分加冗余
4. 跳过 test-prompts 直接评分
5. 一轮改多维度
6. dry_run 比例 > 30% 不告警
7. 静默跳过异常
8. 忽视维度相关簇（dim2/3/4 是相关簇，单独优化 dim3 时常发现 dim2 跟着涨）

## 与 autoresearch 的映射

| autoresearch | Darwin | 说明 |
|:---|:---|:---|
| program.md | SKILL.md（评估 rubric + 约束规则） | 定义目标和约束 |
| train.py | 每个待优化的 SKILL.md | 唯一被优化的资产 |
| val_bpb | 9 维加权总分 | 可量化的目标 |
| git ratchet | keep/revert 机制 | 只保留改进 |
| test set | test-prompts.json | 验证改进是否有效 |
| 全自主运行 | 人在回路 | Skill 好坏比 loss 更微妙 |

## 关联

- [[wiki/concepts/Skill 9 维评估 Rubric]] — Darwin 的核心评估框架
- [[wiki/concepts/Loop Engineering]] — 共享"自主循环"和"人在回路"的底层设计哲学
- [[wiki/concepts/脚本-Skill-Agent三层金字塔]] — Darwin 本身是一个优化 Skills 的 Skill，三层金字塔的"Skill 层"元工具
- [[wiki/sources/横纵分析法 hv-analysis Skill]] — 另一个 Skill 设计案例，hv-analysis 作为"研究 Skill"可与 Darwin 的评估标准对比
