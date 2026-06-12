---
title: "脚本-Skill-Agent 三层金字塔"
type: concept
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/脚本-Skill-Agent三层金字塔]]"
    raw: "[[raw/articles/能用脚本就别用Agent。.md]]"
confidence: medium
summary: "工具使用优先级框架：固定逻辑用脚本，需泛化但不需决策用Skill，需动态规划用Agent；能力不断向下沉淀"
tags:
  - AI工具
  - Agent
  - Skill
  - 自动化
  - 工作流设计
---

# 脚本-Skill-Agent 三层金字塔

## 定义

一个 AI 工具使用优先级的分层框架。核心原则：**能用下层解决问题就不要动用上层**。上层处理"还不确定"的部分，一旦可固化就向下沉淀。

## 三层定义

| 层级 | 特征 | 适用场景 | 反例 |
|------|------|---------|------|
| **脚本（Script）** | 逻辑固定，输入→输出确定，无判断分支 | 定时自动化、数据搬运、格式转换 | 用 Agent 发日报 |
| **Skill** | 需要 LLM 泛化能力，但单步执行、不需自主决策 | 内容打分、文案润色、结构化提取 | 用 Agent 做打分（多步规划是多余的） |
| **Agent** | 需要动态规划、中途调整策略、结果路径不确定 | 竞品分析、代码开发、复杂研究任务 | 用 Agent 做已固化的脚本任务 |

## 核心机制：能力下沉循环

```
Agent（探索不确定）
  ↓ 固化
Skill（封装能力）
  ↓ 再固化
脚本（完全确定）
```

最好的 Agent 使用方式是**让 Agent 创造工具，让工具执行任务**。自己永远只处理那些还没法被固化的部分。

## 与 [[wiki/concepts/脚本-Skill-Agent三层金字塔|Claude 产品矩阵]]的关系

本框架与 Anthropic 的 Claude Chat/Cowork/Code 三层产品矩阵形成映射：Chat=脚本级快速交互，Cowork=Skill 级知识工作自动化，Code=Agent 级动态代码工程。

## 实践原则

1. 每次 Agent 成功完成任务后，自问：这次的工作流程能不能固化成脚本或 Skill？
2. 新任务第一步不是"上 Agent"，而是"能不能脚本化？"
3. 可逆决策速决（选脚本还是 Skill），不可逆影响才深度讨论（Agent 架构）
