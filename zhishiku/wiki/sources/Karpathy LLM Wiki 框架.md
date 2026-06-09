---
title: "Karpathy LLM Wiki 框架"
type: source
created: 2026-06-07
updated: 2026-06-07
sources:
    raw: "[[raw/articles/2026-06-07-llm-wiki.md]]"
confidence: high
summary: "Andrej Karpathy 提出的基于 LLM 的个人知识库构建方法论：三层架构 + 三种操作，用编译式代替检索式"
tags:
  - 知识管理
  - LLM
  - Obsidian
---

## 核心观点

Karpathy 提出了一个与 RAG 截然不同的知识管理范式：**让 LLM 做持久化的知识编译，而非每次查询时从原始文档重新检索拼凑。** RAG 是"需要时现找"，LLM Wiki 是"找到后整理成永久资产，下次直接用"。

## 三层架构

1. **Raw sources（不可变源）**：你收集的原始资料，LLM 只读不写
2. **Wiki（LLM 全权维护）**：LLM 生成的结构化 markdown 文件网络，是核心资产
3. **Schema（CLAUDE.md/AGENTS.md）**：告诉 LLM 结构约定和行为规范，让 LLM 从"通用聊天机器人"变成"有纪律的 wiki 维护者"

## 三种核心操作

| 操作 | 流程 | 产出 |
|------|------|------|
| **Ingest** | 读源 → 提取 → 创建/更新 wiki 页面 → 更新索引 → 追加日志 | 一篇源可能触及 10-15 个 wiki 页面 |
| **Query** | 读 index → 定位相关页面 → 合成回答 → 好答案回写 | 问答结果变成永久 wiki 资产 |
| **Lint** | 扫描矛盾、过时、孤儿页面、缺失交叉引用 | 保持 wiki 健康 |

## 两个索引文件

- **index.md**：按 type 分组的 wiki 页面目录，LLM 查询时先读它定位
- **log.md**：按时间倒序追加的操作记录，方便追溯演化历史

## 为什么有效

维护知识库的真正痛点不是阅读或思考，而是**记账式劳动**——更新交叉引用、保持一致性、标注矛盾。人类放弃 wiki 是因为维护负担增长快于价值增长。LLM 不会无聊、不会忘、一次能改多个文件，维护成本趋近于零。

## 灵感来源

与 Vannevar Bush 的 Memex（1945）一脉相承——私人策划的、文档间有联想轨迹的知识存储。Bush 没能解决的"谁来维护"问题，LLM 解决了。
