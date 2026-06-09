---
title: "RAG 与编译式知识管理的对比"
type: concept
created: 2026-06-07
updated: 2026-06-07
sources:
  - wiki: "[[wiki/sources/Karpathy LLM Wiki 框架]]"
    raw: "[[raw/articles/2026-06-07-llm-wiki.md]]"
  - wiki: "[[wiki/sources/Claude Code 搭建本地 AI 知识库]]"
    raw: "[[raw/videos/2026-06-07-手把手教你用Claude Code和Obsidian搭建本地AI知识库！.md]]"
confidence: high
summary: "RAG（检索增强生成）vs LLM Wiki（编译式）的六维对比，以及各自的适用场景"
tags:
  - LLM
  - 知识管理
  - RAG
---

## 核心差异

RAG 是"每次需要时现找"：上传文件 → LLM 检索相关片段 → 合成回答 → 回答消失在聊天记录里。

LLM Wiki（编译式）是"找到后整理成永久资产，下次直接用"：源文件 → LLM 编译为结构化 wiki → 持续维护 → 每次查询和摄入都在增长 wiki。

## 六维对比

| 维度 | RAG | 编译式（LLM Wiki） |
|------|-----|-------------------|
| 知识存留 | 无积累，每次从零检索 | 持久 wiki，Compound interest |
| 跨文档连接 | 查询时临时拼凑片段 | 预先建立交叉引用，持续更新 |
| 矛盾处理 | 无法发现跨文档矛盾 | Lint 主动扫描并标注 |
| 查询效率 | 每次都要过 raw 源 | 先过 wiki index，直达结构化知识 |
| 维护成本 | 零（无状态） | 需要维护（LLM 做） |
| 适用量级 | 海量文档，变化快 | 精选源，持续深入学习 |

## 各自的适用场景

**RAG 更适合**：一次性问答、无需积累的调研、巨大的非结构化文档集合（如企业知识库）

**编译式更适合**：个人深度学习、长期研究、需要跨源比较和综合的场景

详见 [[LLM Wiki]] 的工作流细节。

## 现实中两者不互斥

编译式知识库的 index.md 本质上是 LLM 可读的索引层——它替代了小规模下的 embedding/向量检索。当 wiki 规模超过 index 承载时，可以引入本地搜索（如 qmd），形成"编译式 + 轻量检索"的混合方案。
