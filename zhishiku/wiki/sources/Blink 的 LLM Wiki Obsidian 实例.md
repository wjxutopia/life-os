---
title: "Blink 的 LLM Wiki Obsidian 实例"
type: source
created: 2026-06-07
updated: 2026-06-07
sources:
    raw: "[[raw/videos/2026-06-07-跟Karpathy学搭建AI知识库-附Obsidian实例.md]]"
confidence: high
summary: "B 站博主 Blink 在 Obsidian 中对 Karpathy LLM Wiki 框架的实战验证，含 2 个源的完整 demo 和三个关键警告"
tags:
  - 知识管理
  - LLM
  - Obsidian
  - 实战案例
---

## 实践内容

Blink 用 Obsidian + Claude Code 实现了 Karpathy 的 LLM Wiki 框架：

- 创建了 `raw/` 存放原始资料（一个 100 页 OpenCloud PDF + 一个 YouTube PAI 视频转录稿）
- 创建了 `wiki/` 分区（concepts/entities/overview/comparison/source-summary 子目录）
- 编写了 Schema 文档，定义了文件结构、frontmatter 约定、三个工作流
- AI 在十几分钟内从 2 个源生成了几十个互联的 wiki 页面

## 三个关键警告

### 1. 原始资料比 wiki 更适合初学
教程、视频等叙事性内容有内在的学习曲线，拆成原子页面反而破坏了这个结构。Wiki 适合**复习和回顾**，不适合**初次学习**。

### 2. AI 生成内容需要验收，不要无脑囤积
"请了一个替你健身的机器人，每天在跑步机上跑步，但你自己的身体有变得更健康吗？"
必须嵌入人类审阅环节，持续改进 Schema，才能产生真正有用的内容。

### 3. 内容不仅要给人看，还要给 AI 看
index.md、log.md、YAML frontmatter 的设计初衷是 AI 可读性。需要区分 `type: ai-generated` 和 `type: human-authored`，方便后续管理。

## 发现的质量问题

AI 生成的交叉引用经常是裸链接——页面底部的"相关页面"区域列出了链接但没有说明**为什么相关**。这需要在 Schema 中明确要求：每个链接必须附带上下文说明。

## 局限

仅用 2 个源做 demo，未测试长期复利效应和质量漂移。Schema 内容未公开。
