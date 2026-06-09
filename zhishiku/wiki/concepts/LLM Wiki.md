---
title: "LLM Wiki"
type: concept
created: 2026-06-07
updated: 2026-06-07
sources:
  - wiki: "[[wiki/sources/Karpathy LLM Wiki 框架]]"
    raw: "[[raw/articles/2026-06-07-llm-wiki.md]]"
  - wiki: "[[wiki/sources/Blink 的 LLM Wiki Obsidian 实例]]"
    raw: "[[raw/videos/2026-06-07-跟Karpathy学搭建AI知识库-附Obsidian实例.md]]"
confidence: high
summary: "Karpathy 提出的基于 LLM 的知识管理范式：让 LLM 做持久化编译，wiki 是 compound interest 的载体"
tags:
  - 知识管理
  - LLM
  - AI
---

## 定义

LLM Wiki 是 Andrej Karpathy 提出的一种个人知识库构建方法论。核心思想：**LLM 不做检索（RAG），做编译——把原始资料编译为结构化的、互联的 markdown 页面网络，并持续维护。**

## 与 RAG 的本质区别

> 📝 参见 [[RAG 与编译式知识管理的对比]] 的详细比较。

| 维度 | RAG | LLM Wiki |
|------|-----|----------|
| 知识存留 | 每次查询从原始文档重新检索 | 一次编译，持久沉淀 |
| 跨文档连接 | 每次查询时临时拼凑 | 预先建立，持续更新 |
| 矛盾处理 | 无 | Lint 扫描并标注 |
| 坐标效应 | 无积累 | 每次摄入和查询都在增长 wiki |

## 三层架构

1. **Raw sources**：不可变源文档（LLM 只读）
2. **Wiki**：LLM 全权维护的 markdown 页面网络（核心资产）
3. **Schema**：告诉 LLM 结构约定和行为规范（CLAUDE.md）

详见 [[wiki/sources/Karpathy LLM Wiki 框架|Karpathy LLM Wiki 框架原文]]。

## 三操作

- **Ingest**：新源进入 → 读源 → 创建/更新 wiki → 更新 index → 追加 log。一篇源可能触及 10-15 个页面。
- **Query**：读 index 定位 → 读 wiki → 合成回答 → 好答案回写 wiki。详见 [[wiki/sources/Blink 的 LLM Wiki Obsidian 实例|Blink 实战]]。
- **Lint**：定期检查矛盾、过时、孤儿页面、无源声明。

## 为什么有效

维护知识库的真正痛点不是阅读或思考，而是**记账式劳动**——更新交叉引用、保持一致性。LLM 零成本做这些，wiki 就能持续存活。灵感来自 Vannevar Bush 的 Memex（1945），Bush 没能解决的"谁来维护"被 LLM 解决了。
