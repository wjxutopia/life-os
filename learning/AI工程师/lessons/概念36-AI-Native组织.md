---
aliases:
  - "AI-Native组织"
---
# 概念 36 — AI-Native 工程组织与流程

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **B**）

**选项 A：反常识/认知冲突**

AI 编程不是"人写代码更快了"——是整个工程组织变了。当 Agent 能以千倍于人的速度生成代码时，瓶颈从"写代码太慢"变成了"验证和审查跟不上代码生成速度"。传统的瀑布式开发（先设计→再开发→再测试）变成了 JIT 规划（先跑原型→验证方向→再写设计文档）。

这不是效率提升——是流程反转。

> 故事方向：从"传统流程 vs AI-Native 流程"的正面对比展开——需求→设计→开发→测试→部署在传统和 AI-Native 团队中分别长什么样。

**选项 B：结果前置** ✅ 默认

Claude Code 团队在 Code w/ Claude SF 2026 上分享的三个实践：
1. **规划 JIT 化**：不再提前写详细设计文档。先让 Agent 快速生成原型→团队评审→决定方向。设计文档在原型验证后才写
2. **"先问 Claude"**：遇到任何技术问题先让 Claude 回答，再决定是否需要人工讨论。Agent 做第一轮调研——上下文收集从"人肉查文档"变成"Agent 调研"
3. **代码审查角色分化**：AI 管风格/测试/反模式（体力型审查），人管法律合规/安全风险/架构一致性（判断型审查）

核心转变：从"人主导编码"到"人主导方向、Agent 执行"。IDE 不再是中心工具——终端和 plan.md 才是。

> 故事方向：三个实践逐一展开——每个实践的"之前 vs 之后"对比。

**选项 C：痛点直击**

你面试 AI 工程师岗位。面试官问你"你觉得 AI-Native 团队应该怎么运转"。如果你只能说"AI 让开发更快了"——竞争力为零。但如果你能说出 JIT 规划、"先问 Claude"的调研模式、代码审查角色分化、plan.md 约束模式——面试官知道你跟上了这个变化。

> 故事方向：面试场景——用五个问题串联五个核心概念：JIT 规划、先问 Claude、审查分化、plan.md、IDE→终端。

---

## 一句话总结

AI-Native 工程组织的核心转变：从"人主导编码"到"人主导方向、Agent 执行"。四个关键实践：规划 JIT 化（先原型再设计文档）、"先问 Claude"（Agent 做第一轮调研）、代码审查角色分化（AI 管体力、人管判断）、Plan.md 约束模式（人与 Agent 之间的"可执行契约"）。瓶颈从"写代码"变成"验证和审查"。

---

## 核心概念

### 什么是 AI Engineer 真正的工作（来自 learn-claude-code README）

Harness = Tools + Knowledge + Observation + Action Interfaces + Permissions：
- **Tools**：文件 I/O、shell、网络、数据库、浏览器
- **Knowledge**：产品文档、领域参考、API spec、风格指南
- **Observation**：git diff、error log、浏览器状态、传感器数据
- **Action**：CLI 命令、API 调用、UI 交互
- **Permissions**：沙箱隔离、审批流、信任边界

核心理念："The model decides. The harness executes. The model reasons. The harness provides context. The model is the driver. The harness is the vehicle."

你的工作不是写智能——是构建智能栖居的世界。"Build the harness well. The model will do the rest."

Claude Code 拆解到本质：一个 Agent loop + tools (bash/read/write/edit/glob/grep) + on-demand skill loading + context compaction + subagent spawning + task system DAG + async mailbox team coordination + worktree-isolated parallel execution + permission governance + hooks + memory persistence + MCP routing。Agent 本身？Claude——训练出来的模型。"The harness did not make Claude smart. Claude was already smart. The harness gave Claude hands, eyes, and a workspace."

### 规划 JIT 化

**传统**：需求来→写详细设计文档→评审设计→开发→测试→部署。设计文档在动手前完成。

**AI-Native**：需求来→让 Agent 快速生成原型→团队评审"能跑的东西"→决定方向→**然后**写设计文档（作为记录，不是作为蓝图）。

逻辑反转的原因：当 Agent 能在几分钟内生成一个可运行的原型时，讨论"你能看到的东西"比讨论"你想象的东西"高效得多。原型不是最终产品——是"让我们对齐理解"的沟通工具。

### "先问 Claude"

**传统**：遇到技术问题→自己查文档/搜 Google/问同事→收集上下文→做出决定。

**AI-Native**：遇到技术问题→先让 Claude 回答→检查回答质量→如果足够→直接采用。如果不够→拿着 Claude 的分析框架再去跟人讨论。

这不是"盲从 AI"——是用 AI 做第一轮调研，把人的精力从"找信息"转移到"判断信息"。上下文收集的时间从 30 分钟降到 30 秒。

### 代码审查角色分化

| | AI 负责 | 人负责 |
|---|---|---|
| 检查什么 | 风格一致性、测试覆盖、常见反模式、命名规范、类型安全 | 法律合规、安全风险、架构一致性、业务逻辑正确性 |
| 性质 | 体力型——规则明确、可自动化 | 判断型——需要上下文理解、需要权衡 |
| 工具 | Linter + AI Review Agent | 人的经验和判断 |

工程瓶颈从"写代码太慢"变成"审查跟不上生成速度"。审查角色分化是唯一能跟上 Agent 生成速度的方式——AI 处理 80% 的可自动化审查，人聚焦 20% 的关键判断。

### Plan.md 约束模式

Plan.md 是人与 Agent 之间的"可执行契约"——不是需求文档，是"做什么/不做什么/怎么验证/分几个 Phase"的结构化约束。

核心思想：不是让 Agent 自由发挥。先写 plan.md 明确定义边界→Agent 在 plan.md 的约束下执行→每完成一个 Phase 对照 plan.md 验证→plan.md 本身也可以根据执行中发现的问题更新。

Plan.md 的作用像"Agent 的 Scaffolding"——它限制 Agent 的行为空间，让 Agent 在可预测的边界内工作。

### 核心转变总结

| | 传统 | AI-Native |
|---|---|---|
| 中心工具 | IDE | 终端 + plan.md |
| 规划时机 | 开发前 | JIT（原型后） |
| 调研方式 | 人肉查文档 | Agent 第一轮 |
| 代码审查 | 人审全部 | AI 审体力、人审判断 |
| 人做什么 | 写代码 | 定方向、验证、审查 |

---

## 故事锚点

2026 年 5 月，Claude Code 团队在 Code w/ Claude SF 上做了一场分享。他们披露了一个细节：当我们遇到任何技术问题时，第一反应不是"查文档"或"问同事"——是"问 Claude"。如果 Claude 的回答够好，直接用。如果不够，拿 Claude 给的分析框架再去跟人讨论。

这个习惯已经刻进了团队的肌肉记忆。"先问 Claude"不是盲从——是承认 AI 在做第一轮信息收集和分析上比人快两个数量级。人的精力应该放在 AI 做不到的事上：判断方向、权衡取舍、审查关键风险。

他们还说了一个细节：代码审查不再是"一个人看另一个人写的代码"。AI 负责风格、测试覆盖、反模式——这些体力型审查。人负责法律合规、安全风险、架构一致性——这些判断型审查。如果一个人花 30 分钟审查一个 PR，20 分钟花在"能自动化"的事情上——这是浪费。

这些实践听起来像"小优化"——但它们合在一起描述的是一次工程组织的范式转变。就像 20 年前从 Waterfall 到 Agile 的转变一样——工作的流程变了，团队的结构变了，人的角色变了。 [来源: 研究缓存 concept-36 + learn-claude-code]

---

## 常识纠正

- **"AI-Native = 全部用 AI 写代码"** → 核心是"人主导方向、Agent 执行"——不是不要人，是人的角色从"编码者"变成"方向制定者+验证者"。
- **"先问 Claude = 放弃思考"** → 是把精力从"找信息"转移到"判断信息"。AI 做信息收集（快但不一定对），人做判断（慢但必须对）。
- **"Plan.md 就是需求文档"** → Plan.md 是可执行契约——包含明确的"做什么/不做什么/怎么验证/分几个 Phase"。比需求文档更结构化、更可验证。

---

## 回连

- 概念 28（Harness Engineering）— Plan.md 本质是 Harness 层的约束文件——限制 Agent 的行为空间
- 概念 29（AI 编程 Agent）— Claude Code/Cursor 等工具是 AI-Native 工作流的基础设施
- 概念 34（Agent Skills）— Skills 是"先问 Claude"的回答质量保障——让 AI 拿到正确的领域方法论

---

## 来源

- learn-claude-code README — Harness Engineering 哲学宣言、"Model=driver, Harness=vehicle"、Harness 五要素
- Claude Code 团队 Code w/ Claude SF 2026 分享
- 研究缓存 concept-36-ai-native-org.md（13 条，2026-06-07）

## 关联概念
- [[learning/AI工程师/lessons/概念36-AI-Native组织.md|AI-Native组织]]
