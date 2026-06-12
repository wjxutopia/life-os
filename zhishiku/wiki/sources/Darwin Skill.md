---
title: "Darwin Skill — 自主 Skill 优化器"
type: source
created: 2026-06-11
updated: 2026-06-11
sources:
  - wiki: "[[wiki/sources/Darwin Skill]]"
    raw: "https://github.com/alchaincyf/darwin-skill"
confidence: medium
summary: "花叔开发的自主 Skill 优化器 v2.0，受 Karpathy autoresearch 启发，吸收微软 SkillLens+SkillOpt 论文，9 维 rubric 评估 + git 棘轮机制 + 人在回路三层守关"
tags:
  - Skill
  - 自主优化
  - 评估框架
  - Agent
  - 花叔生态
---

# Darwin Skill

**来源**：[GitHub - alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill)
**版本**：v2.0（2026-05-28）
**作者**：花叔（Alchain）

---

## 源摘要

一个让 Agent Skill 自我进化的系统。核心理念来自 Karpathy autoresearch——"只保留可测量的改进，其余全部回滚"——从模型训练搬到 Skill 优化。

### 设计哲学（5 条核心原则）

1. **单一可编辑资产** — 每次只改一个 SKILL.md，变量可控
2. **双重评估** — 结构评分（静态分析）+ 效果验证（跑测试看输出）
3. **棘轮机制** — 只保留改进，自动回滚退步，分数只升不降
4. **独立评分** — 评分用子 agent，避免"自己改自己评"（SkillLens 实证 LLM 自评准确率仅 46.4%）
5. **人在回路** — 每个 Skill 优化完后暂停等用户确认

### 9 维评估 Rubric（总分 100）

基于微软 SkillLens 论文（arXiv 2605.23899）实证——LLM-as-judge 评估准确率仅 46.4%，加入 meta-skill 三维度后提升到 73.8%。

**结构维度（59 分）**：
- Frontmatter 质量（7）— name/description/触发词规范
- 工作流清晰度（12）— 步骤明确、每步有输入输出
- 失败模式编码（12）— 显式 if-then fallback 路径（SkillLens 维度）
- 检查点设计（6）— 🔴/STOP 显性标记
- 可执行具体性（17）— 禁"建议/可以考虑/灵活把握"（SkillLens 维度）
- 资源整合度（4）

**效果维度（35 分）**：
- 整体架构（12）
- 实测表现（23）— 用 test-prompts 跑一遍，对比带/不带 skill 输出

**Meta-skill 维度（6 分）**：
- 反例与黑名单（6）— 必须有"不要做什么"的反例清单（SkillLens 维度）

### 优化循环（Phase 0-3）

```
Phase 0 → Phase 0.5（设计测试 prompt）→ Phase 1（基线评估）→ 🔴 CHECKPOINT
→ Phase 2（优化循环：诊断→改进→评估→决策）→ 每 skill 后 🔴 CHECKPOINT
→ Phase 2.5（探索性重写，按需）→ Phase 3（汇总报告 + 成果卡片）
```

关键机制：
- **棘轮**：新分 > 旧分→保留，否则 git revert
- **早停**：连续 2 轮 Δ < 2 分 → break
- **独立评委**：每轮 2 个新子 agent（不复用，避免锚定）
- **干跑控制**：dry_run > 30% → 评估失效警告

### 8 条反例黑名单

每条来自真实踩坑：同 context 自评自改、git reset --hard 当回滚、为凑分加冗余、跳过 test-prompts 直接评分、一轮改多维度、dry_run 过多、静默跳过异常、忽视维度相关簇。

### 学术依据

- **SkillLens**（arXiv 2605.23899）：Microsoft Research，9 维 rubric 实证来源
- **SkillOpt**（arXiv 2605.23904）：Microsoft Research，validation-gated edits 形式化框架。2026-06-03 官方仓库把 darwin-skill 列入集成名单
- **autoresearch**：Karpathy，本 Skill 1.0 的原始灵感

### 实战数据

- huashu-gpt-image：80.8 → 91.5 → 91.65（+10.85，6 独立评委共识）
- huashu-weread-advisor：+14.9
- claude-design：+16.5
- darwin-skill 自评：86.05 → 92.05 → 92.7

---

## 魔鬼代言人质疑

### 质疑 1：实证基础的样本量问题

三个实战案例（huashu-gpt-image / huashu-weread-advisor / claude-design）全部来自花叔自己的 Skill 生态。6 个独立评委达成共识证明 rubric 在花叔生态内部一致，但不证明它在其他风格/领域的 Skill 上同样有效。"独立评委"的真实独立性也存疑——它们都是用同一套 Claude 模型跑的，共享相同的底层偏见。

### 质疑 2：棘轮机制的暗面——局部最优

棘轮保证"每次改动都是正向的"，但这意味着系统天然偏向微小增量改进，抗拒需要"先降后升"的结构性重写。Phase 2.5 的探索性重写机制部分解决了这个问题，但触发条件是"连续 2 个 skill 都在 round 1 break"——这个条件本身就是棘轮逻辑的产物，趋向于保守触发。

### 质疑 3：rubric 本身是一个需要被优化的 Skill

Darwin 的 rubric 是基于 SkillLens 论文设计的，但 SkillLens 论文本身研究的也是"如何评估 AI 生成的 Skill 质量"——这构成了一个循环：Darwin 用 AI 研究的框架来评估 AI 生成的 Skill，而 Darwin 自己也是一个 AI 生成的 Skill。rubric 的质量直接决定了优化的方向是否正确，但 rubric 本身没有被独立验证。

### 综合判断

**confidence: medium**。理由：
- 有学术论文支撑（SkillLens + SkillOpt），但论文本身是预印本
- 有实战数据但样本集中于单一生态
- GitHub 开源、文档完整、v2.0 有版本演化
- 微软 SkillOpt 官方集成提供了第三方认可
