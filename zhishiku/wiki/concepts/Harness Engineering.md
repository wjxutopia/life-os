---
title: "Harness Engineering"
type: concept
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-GLM]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析法深度研究GLM.md]]"
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-DeepSeek]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告DeepSeek.md]]"
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-Kimi]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告kimi.md]]"
confidence: medium
summary: "AI Agent 的运行时工程——定义 Agent 在什么环境下干活，是 Loop Engineering 的直接前驱。核心等式：Agent = 大模型 + Harness。解决了 AI 从工具到 Agent 的质变，但留下三个结构性瓶颈：人力依赖、并行缺失、记忆断裂。"
tags:
  - AI工程化
  - Agent
  - 运行时
  - 软件工程
---

# Harness Engineering（管控工程）

## 定义

Harness Engineering 是 AI Agent 的"运行时工程"——定义 Agent 在什么环境下干活：它能用什么工具、有什么权限、在什么边界内操作、怎么接收反馈、怎么处理异常。它不是让模型裸奔，而是给它一个有工具、有权限、有反馈、有边界的运行时。

行业等式：**Agent = 大模型 + Harness**。

> 详见 [[Loop Engineering]] 中四种范式的完整对比。Harness 是 Loop 的基础设施——Harness 让单个 Agent 能跑，Loop 让一组 Agent 持续自运行。

## 核心洞察

Harness Engineering 要解决的核心问题是**人机协同的工程化**——不是写出一个更聪明的 AI，而是设计一个 AI 能在其中有效工作的工程环境。

GLM 分析报告将 Harness 定位为第三级范式（Prompt → Context → Harness → Loop），是一次质变——它让 AI 从"回答问题的工具"变成了"能在工程环境里行动的 Agent"。

与 Prompt Engineering 的本质差异：

| 维度 | Prompt Engineering | Harness Engineering |
|------|-------------------|---------------------|
| 核心理念 | 说清楚要什么 | 搭好工程环境 |
| 实现方式 | 文本指令 | 工具集 + 权限 + 边界 |
| 可靠性 | 脆弱（prompt 失效无保护） | 强（有验证循环的 Agent 成功率提升 50-80%） |
| 工程边界 | 无 | 有（sandbox、hooks、permission） |
| 规模 | 单任务 | 单 Agent 多任务 |

## 三大来源的体系化阐述

### Birgitta Bockeler：Martin Fowler 网站的奠基性长文（2025 年 4 月）

GLM 和 DeepSeek 两篇分析报告都重点引用了这篇长文。Bockeler 在 Martin Fowler 网站系统阐述了 Harness Engineering，形成了行业共识等式 Agent = Model + Harness。文章的突破在于：首次把 Agent 运行时从"各团队自己 hack"变成"一个可以工程化的独立领域"。

Harness 的范围包括：prompt、tools、context policy、hooks、sandbox、subagents、feedback loops、recovery paths。

### Addy Osmani：Guides 与 Sensors 的拆解（2026 年 4 月）

GLM 分析报告引用了 Osmani 在 2026 年 4 月 19 日发表的《Agent Harness Engineering》，其中将 harness 拆为两个子系统：

- **Guides（前馈控制）**：规则、技能文档、架构文档——告诉 Agent"应该怎么做"，在行动之前提供约束和方向
- **Sensors（反馈控制）**：测试、lint、typecheck——告诉 Agent"你做对了吗"，在行动之后提供验证信号

这个拆解奠定了 Loop Engineering 中 State 和 Sub-agents 原语的设计哲学：前馈控制对应 Skills 原语（知识固化），反馈控制对应 Sub-agents 原语（制造与审查分离）。Osmani 明确说：Loop Engineering sits one floor above the harness。

### Anthropic：Planner-Generator-Evaluator 三角色架构

GLM 分析报告详细论述了 Anthropic 的长时应用 harness 架构：把任务拆成 **planner（规划者）、generator（生成者）、evaluator（评估者）** 三个角色，让不同模块各司其职。这个三角色架构是 Loop Engineering 中 Sub-agents 原语的设计蓝本——制造与审查分离的思想直接来源于此。

两个产品实现在同一方向走了不同路线：
- **Claude Code**：终端原生，通过 git worktree 隔离并行 Agent，通过 MCP 协议连接外部工具。SWE-bench Verified 得分 72.5%，token 效率比 Cursor 高约 5.5 倍。但有过质量波动——2026 年 4 月曾从 83.3% 准确率跌到 68.3%
- **OpenAI Codex App**：云端沙箱，Agent 在隔离环境运行，不影响开发者本地。适合"丢出去等结果"的大型任务。周活 300 万用户。不足的是 Agent 在开发者最后检查点之后难以回到正确路径

## 工程层级中的位置

Daniel Demmel 提出的四层层级（GLM 和 DeepSeek 均引用）：

```
Prompt Engineering  <  Context Engineering  <  Feedback Loop Engineering  <  Harness Engineering
```

Harness 位于最顶层——前三层解决的是"说什么"和"看什么"和"怎么验证"，Harness 解决的是"在哪跑"。但 Demmel 自己也承认，Harness 之上还需要一层——即后来的 [[Loop Engineering]]。

## 与 Loop Engineering 的关系

这是理解 Loop Engineering 最关键的一组关系。Addy Osmani 明确说：**Loop Engineering sits one floor above the harness**。

**Harness 是车，Loop 是自动驾驶系统。** Harness 解决"车能不能跑"——引擎（Agent）、方向盘（工具调用）、刹车（安全边界）、仪表盘（反馈机制）。Loop 解决"车能不能自己决定去哪、怎么走、什么时候停"——导航（Automations）、车队调度（Worktrees）、维修手册（Skills）、对外通信（Connectors）、双人核查（Sub-agents）、行车记录（State）。

Loop Engineering 的六原语中，有三个直接回应了 Harness 的结构性瓶颈（详见 [[Loop Engineering]] 四级台阶章节）：

- 人力依赖 → 被 **Automations** 解决
- 并行缺失 → 被 **Worktrees** 解决
- 记忆断裂 → 被 **State/Memory** 解决

## 三个结构性瓶颈

GLM 分析报告对 Harness 的结构性瓶颈给出了最详细的论述，指出即便 Harness Engineering 做到了最好，三个问题在工程实践中仍会反复碰壁：

### 瓶颈一：人力依赖

Harness 架构下，每一项任务都需要手动触发、手动输入指令、人工判定结果。工程师是唯一的调度中枢。当任务数量超过一个人的认知带宽，整个系统就会堵塞。Boris Cherny 曾经一天合并 150 个 PR，如果每个 PR 都要他手动启动和审查，24 小时也不够用。

### 瓶颈二：并行缺失

一个 Harness 只管一个 Agent。当你需要同时处理十个 bug 修复、三个功能开发、两个代码审查时，多 Agent 在同一代码仓库同时操作，文件覆盖和分支冲突几乎不可避免。Steinberger 日常同时跑 5-10 个编程代理，如果没有并行隔离机制，产出的代码在合并阶段变成灾难。

### 瓶颈三：记忆断裂

每次会话结束，Agent 就失忆了。下次启动同一个任务，你得从头讲解项目背景、编码规范、历史踩坑记录。这不只是效率问题——反复重新灌输信息中，遗漏和偏差不断累积，幻觉概率随之上升。

这三个瓶颈共享一个前提：**人是驱动者**。每一轮任务都由人发起，每一个结果都由人判读，每一次迭代都由人触发——工程师坐在方向盘后面，全程手动驾驶。Loop Engineering 跨过了这条线。
