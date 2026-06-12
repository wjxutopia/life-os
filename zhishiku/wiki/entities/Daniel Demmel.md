---
title: "Daniel Demmel"
type: entity
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-GLM]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析法深度研究GLM.md]]"
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-DeepSeek]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告DeepSeek.md]]"
confidence: medium
summary: "21 年软件工程经验，Feedback Loop Engineering 提出者，将反馈循环定位为 Context 和 Harness 之间的独立工程层"
tags:
  - 人物
  - 软件工程
  - AI工程化
  - Feedback Loop Engineering
---

# Daniel Demmel

拥有 21 年经验的软件工程师，Feedback Loop Engineering 的提出者。

## 核心贡献

2026 年 1 月提出 **Feedback Loop Engineering**，定位在 Context Engineering 和 Harness Engineering 之间。他的层级体系：**Prompt Engineering < Context Engineering < Feedback Loop Engineering < Harness Engineering**。

核心洞察：反馈循环是连接「输入什么」和「怎么控制」之间的结缔组织——它决定了 Agent 是否能发现自己的错误。

## 方法论

构建「闭环系统」让 Agent 能编译、运行、调试、截图、访问真实 API。核心实践包括：
- 浏览器调试 CLI（让 Agent 检查前端渲染结果）
- 生产级可观测性（让 Agent 看到真实运行状态）
- 严格的 linting 和类型系统（作为最基础的反馈层）

## 与 Loop Engineering 的关系

Feedback Loop Engineering 是 Loop Engineering 中「验证」环节的深度展开。两者的区别在于视角：Demmel 关注「怎么让 Agent 验证自己的工作」，Loop Engineering 关注「怎么把验证变成系统的一部分而非人的负担」。

## 关联页面

- Feedback Loop Engineering — 他提出的范式
- [[wiki/concepts/Loop Engineering]] — 在此基础上的更高层范式
- [[wiki/entities/Addy Osmani]] — Loop Engineering 的系统化者
